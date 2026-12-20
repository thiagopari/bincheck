"""BinCheck x Adaption runs (Arbiter Hacks). Spending is capped at 200 credits.

Steps that spend credits or upload require --yes; without it they only print the quote.
Key: set ADAPTION_API_KEY in your environment (never print it).
  python adaption_run.py seed                  # local: data/rules.tsv -> data/seed.csv + bincheck.html
  python adaption_run.py selftest              # offline: the 200-credit guard works
  python adaption_run.py quote                 # read-only: pilot + bulk quotes, balance
  python adaption_run.py pilot --yes           # invent 100 EN rows          (~10 credits)
  python adaption_run.py upload --yes          # upload data/seed.csv        (0 credits)
  python adaption_run.py adapt ID --yes        # seed adapt + es/pt/zh       (~24 credits)
  python adaption_run.py bulk --yes            # invent 300 rows x 4 langs   (120 credits)
  python adaption_run.py fetch ID NAME         # wait, save evaluation + rows to out/NAME*
"""
import argparse, csv, json, re, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA, OUT = ROOT / "data", ROOT / "out"
LEDGER, START = OUT / "ledger.jsonl", OUT / "start_balance"
CAP = 200
LANGS = {"languages": ["es", "pt", "zh"], "sample_rate": 1.0}
PROMPT = (
    "Household waste-sorting questions from Boston, Massachusetts residents. Each prompt describes one item a resident "
    "wants to get rid of: its material and condition (greasy, food residue, bagged, broken, mixed materials), asked "
    "casually. The completion names the correct City of Boston stream (blue recycling cart, trash, store bag drop-off, "
    "Zero Waste Day, special item pickup, scrap metal yard, clothing drop-off or donation, food waste bin), gives a "
    "one-line reason, and a short preparation instruction such as empty, rinse, no plastic bags, or remove the cap."
)
# Dec 5: the pilot's invented answers broke these Boston rules (all 14 pizza-box rows said trash), so bulk quotes them
# word for word from data/rules.tsv. The pilot ran on PROMPT alone; its 54% is the before-the-fix number.
BULK_RULES = ("R04", "R08", "R03", "R01")


def prompt(step):
    if step != "bulk":
        return PROMPT
    rules = {r["id"]: r for r in csv.DictReader((DATA / "rules.tsv").open(), delimiter="\t")}
    lines = [f"- {rules[i]['items'].replace('|', ', ')}: {rules[i]['answer']}" for i in BULK_RULES]
    return PROMPT + " Boston rules the completions must follow:\n" + "\n".join(lines)


def client():
    from adaption import Adaption
    return Adaption()


def spent():
    return sum(json.loads(l)["credits"] for l in LEDGER.open()) if LEDGER.exists() else 0


def start(balance):
    """Account balance at the first quote; the cap also holds against it, not only the ledger."""
    OUT.mkdir(exist_ok=True)
    if not START.exists():
        START.write_text(str(balance))
    return float(START.read_text())


def balance(c):
    return c.datasets.invent(dataset_prompt=PROMPT, rows=1, name="balance", estimate=True).available_credits


def guard(label, est, yes, bal):
    used = max(spent(), start(bal) - bal)
    left = CAP - used
    print(f"{label}: quote {est} credits, {left} left under the {CAP}-credit cap (ledger {spent()}, balance {bal})")
    if est > left:
        sys.exit("Over the cap: stopping before any spend.")
    if not yes:
        sys.exit("Quote only. Rerun with --yes to spend.")
    log(label, est, "pending")  # logged before the spend, so a crash mid-call still counts toward the cap


def log(step, credits, dataset_id):
    OUT.mkdir(exist_ok=True)
    with LEDGER.open("a") as f:
        f.write(json.dumps({"t": time.strftime("%F %T"), "step": step, "credits": credits, "dataset_id": dataset_id}) + "\n")
    print(f"{step}: {credits} credits, dataset {dataset_id} (logged to out/ledger.jsonl)")


def seed(_):
    rules = list(csv.DictReader((DATA / "rules.tsv").open(), delimiter="\t"))
    with (DATA / "seed.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["prompt", "completion"])
        for r in rules:
            w.writerow([r["q1"], r["answer"]])
            w.writerow([r["q2"], r["answer"]])
    print(f"data/seed.csv: {2 * len(rules)} rows from {len(rules)} rules")
    page = ROOT / "bincheck.html"
    data = json.dumps([{**r, "items": r["items"].split("|")} for r in rules], ensure_ascii=False).replace("</", "<\\/")
    page.write_text(re.sub(r'(<script id="rules" type="application/json">).*?(</script>)',
                           lambda m: m[1] + data + m[2], page.read_text(), count=1, flags=re.S))
    print("bincheck.html: rules embedded")


def invent(rows, translate, yes, step):
    c = client()
    kw = dict(dataset_prompt=prompt(step), rows=rows, name=f"BinCheck Boston sorting ({step})")
    if translate:
        kw["translate"] = LANGS
    q = c.datasets.invent(**kw, estimate=True)
    guard(step, q.estimated_credits, yes, q.available_credits)
    r = c.datasets.invent(**kw, idempotency_key=f"bincheck-{step}")
    log(step, 0, r.id)


def quote(_):
    c = client()
    for step, rows, tr in [("pilot", 100, False), ("bulk", 300, True)]:
        kw = dict(dataset_prompt=prompt(step), rows=rows, name="quote", estimate=True)
        if tr:
            kw["translate"] = LANGS
        q = c.datasets.invent(**kw)
        print(f"{step}: {q.estimated_credits} credits (balance {q.available_credits})")
    print(f"logged spend so far: {spent()} of {CAP}; start balance {start(q.available_credits)}")


def upload(a):
    if not a.yes:
        sys.exit("Uploads data/seed.csv to Adaption. Rerun with --yes.")
    r = client().datasets.upload_file(str(DATA / "seed.csv"), name="BinCheck Boston seed")
    log("upload", 0, r.dataset_id)


def adapt(a):
    c = client()
    kw = dict(column_mapping={"prompt": "prompt", "completion": "completion"}, translate=LANGS,
              brand_controls={"hallucination_mitigation": True})
    q = c.datasets.adapt(a.dataset_id, **kw, estimate=True)
    if q.estimated_credits_consumed > 40:  # planned at ~24 credits
        sys.exit(f"Adapt quote {q.estimated_credits_consumed} is over 40 (planned ~24): stopping before any spend.")
    guard("adapt", q.estimated_credits_consumed, a.yes, balance(c))
    r = c.datasets.adapt(a.dataset_id, **kw, job_specification={"idempotency_key": f"bincheck-adapt-{a.dataset_id}"})
    log("adapt", 0, r.dataset_id)


def fetch(a):
    c = client()
    OUT.mkdir(exist_ok=True)
    print("status:", c.datasets.wait_for_completion(a.dataset_id).model_dump(exclude_none=True))
    ev = c.datasets.wait_for_evaluation(a.dataset_id)
    (OUT / f"{a.name}_evaluation.json").write_text(ev.model_dump_json(indent=2, exclude_none=True))
    c.datasets.download(a.dataset_id, file_format="jsonl").write_to_file(OUT / f"{a.name}.jsonl")
    print(f"out/{a.name}.jsonl + out/{a.name}_evaluation.json (evaluation {ev.status})")


def selftest(_):
    """Offline: the cap holds against the ledger and against the balance drop."""
    import tempfile
    global OUT, LEDGER, START
    OUT = Path(tempfile.mkdtemp())
    LEDGER, START = OUT / "ledger.jsonl", OUT / "start_balance"
    guard("a", 150, True, 1500)  # logs 150 as pending
    for est, bal in [(60, 1500), (10, 1300)]:  # ledger 150+60 > 200; balance down 200, so 0 left
        try:
            guard("b", est, True, bal)
            raise AssertionError(f"guard let {est} through")
        except SystemExit as e:
            assert "Over the cap" in str(e), e
    print("selftest ok: guard stops on the ledger and on the balance")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(required=True)
    for name, fn in [("seed", seed), ("quote", quote), ("upload", upload), ("selftest", selftest)]:
        s = sub.add_parser(name)
        s.set_defaults(fn=fn)
        s.add_argument("--yes", action="store_true")
    sub.add_parser("pilot").set_defaults(fn=lambda a: invent(100, False, a.yes, "pilot"))
    sub.add_parser("bulk").set_defaults(fn=lambda a: invent(300, True, a.yes, "bulk"))
    for name in ("pilot", "bulk"):
        sub.choices[name].add_argument("--yes", action="store_true")
    s = sub.add_parser("adapt")
    s.add_argument("dataset_id")
    s.add_argument("--yes", action="store_true")
    s.set_defaults(fn=adapt)
    s = sub.add_parser("fetch")
    s.add_argument("dataset_id")
    s.add_argument("name")
    s.set_defaults(fn=fetch)
    a = p.parse_args()
    a.fn(a)
