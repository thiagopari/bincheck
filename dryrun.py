"""Offline dry-run of the Dec 5 Adaption sequence (pilot, upload, adapt, bulk; see "How the dataset was built
and checked" in README.md) against a fake client.

  python dryrun.py

No network: the API key is dropped, adaption.Adaption() raises, sockets refuse to connect, and
adaption_run.client returns a fake whose every call is bound against the real SDK 0.20.0 signature
and parameter TypedDicts. Last line: DRYRUN PASS or DRYRUN FAIL: ...
"""
import argparse, csv, hashlib, inspect, json, os, re, socket, subprocess, sys, tempfile, typing
from pathlib import Path

os.environ.pop("ADAPTION_API_KEY", None)
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))


def _no_net(*a, **k):
    raise RuntimeError("dryrun: network call attempted")


socket.socket.connect = socket.socket.connect_ex = _no_net
socket.create_connection = _no_net

import adaption
from adaption._response import BinaryAPIResponse
from adaption.resources.datasets.datasets import DatasetsResource
from adaption.types import (DatasetAdaptResponse, DatasetGetEvaluationResponse, DatasetGetStatusResponse,
                            DatasetInventResponse, dataset_adapt_params, dataset_download_params, dataset_invent_params)
from adaption.types.datasets.upload_complete_by_id_response import UploadCompleteByIDResponse


def _no_client(self, *a, **k):
    raise RuntimeError("dryrun: real adaption.Adaption() constructed")


adaption.Adaption.__init__ = _no_client

import adaption_run, eval_rules  # noqa: E402

RULES = eval_rules.RULES
PARAMS = {"invent": dataset_invent_params.DatasetInventParams, "adapt": dataset_adapt_params.DatasetAdaptParams,
          "download": dataset_download_params.DatasetDownloadParams}


# ---------- SDK conformance checks (bind only, never call) ----------
def _unwrap(tp):
    """Strip Optional / Union-with-Omit down to the useful hint."""
    args = [a for a in typing.get_args(tp) if a is not type(None) and getattr(a, "__name__", "") != "Omit"]
    if typing.get_origin(tp) is typing.Union and len(args) == 1:
        return _unwrap(args[0])
    return tp


def _check_value(where, tp, v):
    tp = _unwrap(tp)
    if typing.get_origin(tp) is typing.Literal:
        assert v in typing.get_args(tp), f"{where}={v!r} not in {typing.get_args(tp)}"
    elif hasattr(tp, "__required_keys__"):  # TypedDict
        assert isinstance(v, dict), f"{where} must be a dict"
        hints = typing.get_type_hints(tp)
        # the SDK uses `from __future__ import annotations`, so __required_keys__ is empty; read Required[] from the hints
        required = {k for k, h in typing.get_type_hints(tp, include_extras=True).items()
                    if getattr(typing.get_origin(h), "_name", "") == "Required" or "Required" in repr(typing.get_origin(h))}
        extra, missing = set(v) - set(hints), (set(tp.__required_keys__) | required) - set(v)
        assert not extra, f"{where}: keys the SDK does not define: {sorted(extra)}"
        assert not missing, f"{where}: missing required keys: {sorted(missing)}"
        for k, sub in v.items():
            _check_value(f"{where}.{k}", hints[k], sub)


def conform(method, *args, **kw):
    fn = getattr(DatasetsResource, method)
    inspect.signature(fn).bind(None, *args, **kw)  # raises TypeError on kwargs the SDK rejects
    if method in PARAMS:
        hints = typing.get_type_hints(PARAMS[method])
        for k, v in kw.items():
            if k in hints:
                _check_value(f"{method}.{k}", hints[k], v)


# ---------- realistic download rows ----------
L10N = {  # per stream: es, pt, zh answer heads, worded so eval_rules.TERMS can place them
    "recycling": ("Contenedor azul de reciclaje.", "Carrinho azul de reciclagem.", "放进蓝色回收桶。"),
    "trash": ("Basura.", "Lixo comum.", "普通垃圾。"),
    "store_dropoff": ("Llévalo a la tienda: punto de entrega de bolsas.", "Leve à loja: ponto de entrega de sacolas.", "请带到超市的塑料袋回收点。"),
    "zero_waste_day": ("Zero Waste Day o un comercio que lo acepte.", "Zero Waste Day ou uma loja que aceite.", "零废弃日（Zero Waste Day）。"),
    "special_pickup": ("Recogida especial gratuita, con cita.", "Coleta especial gratuita, com agendamento.", "特殊物品收集，需要预约。"),
    "scrap_yard": ("Depósito de chatarra.", "Ferro-velho (sucata).", "送到废金属回收站。"),
    "donate": ("Donar o contenedor de ropa.", "Doar ou ponto de coleta de roupas.", "捐赠或放进旧衣回收箱。"),
    "food_waste": ("Contenedor de residuos de comida (Project Oscar).", "Lixeira de restos de comida (Project Oscar).", "厨余垃圾桶（Project Oscar）。"),
}
ASK = {"es": "¿Dónde va {}?", "pt": "Onde vai {}?", "zh": "{}应该扔到哪里？"}
TAIL = {"es": " Sigue las indicaciones de la ciudad de Boston.", "pt": " Siga as orientações da cidade de Boston.", "zh": "请按波士顿市的要求处理。"}
LANG_IDX = {"es": 0, "pt": 1, "zh": 2}
TEMPLATES = ["Where does a {} go in Boston?", "Can I put a {} in the blue bin?", "How do I get rid of a {}?",
             "{} - trash, recycling or something else?", "My building manager says the {} goes in trash. True?"]


def _en_rows(n):
    """n invented English rows cycling the rule items; every 25th answer is vague (unclassified)."""
    items = [(r, k) for r in RULES for k in r["items"].split("|")]
    out = []
    for i in range(n):
        r, k = items[i % len(items)]
        comp = "It depends on your building; check with the city first." if i % 25 == 24 else r["answer"]
        out.append((TEMPLATES[i % len(TEMPLATES)].format(k), comp, r, k))
    return out


def _translations(join, r, k, src_prompt, src_comp, original):
    rows = []
    for lang in ("es", "pt", "zh"):
        rows.append({"original_prompt": src_prompt if original else None, "original_completion": src_comp if original else None,
                     "enhanced_prompt": ASK[lang].format(k), "enhanced_completion": L10N[r["stream"]][LANG_IDX[lang]] + TAIL[lang],
                     "target_language_code": lang, "translation_join_id": join})
    return rows


def rows_for(kind, n):
    rows = []
    if kind == "seed":
        seed = list(csv.DictReader((ROOT / "data" / "seed.csv").open()))
        for i, s in enumerate(seed):
            r = RULES[i // 2]
            join = f"seed-{i}"
            rows.append({"original_prompt": s["prompt"], "original_completion": s["completion"],
                         "enhanced_prompt": s["prompt"], "enhanced_completion": s["completion"] + " Check boston.gov for updates.",
                         "target_language_code": None, "translation_join_id": join})
            rows += _translations(join, r, r["items"].split("|")[0], s["prompt"], s["completion"], True)
        return rows
    translate = kind == "bulk"
    for i, (p, c, r, k) in enumerate(_en_rows(n)):
        join = f"{kind}-{i}"
        rows.append({"original_prompt": None, "original_completion": None, "enhanced_prompt": p, "enhanced_completion": c,
                     "target_language_code": None, "translation_join_id": join})
        if translate:
            rows += _translations(join, r, k, None, None, False)
    return rows


# ---------- fake client ----------
class FakeBinary:
    def __init__(self, data):
        self.data = data

    def write_to_file(self, file):
        inspect.signature(BinaryAPIResponse.write_to_file).bind(None, file)
        Path(file).write_bytes(self.data)


class FakeDatasets:
    def __init__(self, quotes, balance=1500.0):
        self.quotes, self.balance, self.calls, self.kinds, self.n = quotes, balance, [], {}, 0

    def _new(self, kind):
        self.n += 1
        did = f"ds_{kind}_{self.n:03d}"
        self.kinds[did] = kind
        return did

    def invent(self, **kw):
        conform("invent", **kw)
        step = "balance" if kw.get("rows") == 1 else ("bulk" if kw.get("translate") else "pilot")
        est = self.quotes[step]
        self.calls.append(("invent", step, bool(kw.get("estimate"))))
        base = dict(estimate=bool(kw.get("estimate")), name=kw.get("name", "x"), training_type="instruction_dataset",
                    domains=["home.waste"], subdomains=[], rows=kw["rows"], estimated_credits=est, available_credits=self.balance)
        if kw.get("estimate"):
            return DatasetInventResponse.model_validate(base)
        self.balance -= est
        did = self._new(step)
        self.kinds[did] = (step, kw["rows"])
        return DatasetInventResponse.model_validate({**base, "id": did, "status": "running", "created_at": "2026-12-05T15:10:00Z"})

    def upload_file(self, path, **kw):
        conform("upload_file", path, **kw)
        assert Path(path).is_file(), path
        self.calls.append(("upload", None, False))
        did = self._new("seed")
        self.kinds[did] = ("seed", 0)
        return UploadCompleteByIDResponse.model_validate({"dataset_id": did, "status": "awaiting_input"})

    def adapt(self, dataset_id, **kw):
        conform("adapt", dataset_id, **kw)
        assert dataset_id in self.kinds, f"adapt on unknown dataset {dataset_id}"
        est = self.quotes["adapt"]
        self.calls.append(("adapt", dataset_id, bool(kw.get("estimate"))))
        body = {"estimatedMinutes": 6.0, "estimatedCreditsConsumed": est, "estimate": bool(kw.get("estimate")),
                "multimodalPricingApplied": False}
        if not kw.get("estimate"):
            self.balance -= est
            body |= {"run_id": "run_001", "dataset_id": dataset_id}
        return DatasetAdaptResponse.model_validate(body)

    def wait_for_completion(self, dataset_id, **kw):
        conform("wait_for_completion", dataset_id, **kw)
        return DatasetGetStatusResponse.model_validate({"dataset_id": dataset_id, "status": "succeeded",
                                                        "row_count": len(self._rows(dataset_id))})

    def wait_for_evaluation(self, dataset_id, **kw):
        conform("wait_for_evaluation", dataset_id, **kw)
        return DatasetGetEvaluationResponse.model_validate({"dataset_id": dataset_id, "status": "succeeded", "quality": {
            "grade_before": "C", "grade_after": "B", "score_before": 6.2, "score_after": 8.1,
            "percentile_after": 74.0, "improvement_percent": 30.6}})

    def download(self, dataset_id, **kw):
        conform("download", dataset_id, **kw)
        rows = self._rows(dataset_id)
        return FakeBinary("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode())

    def _rows(self, dataset_id):
        kind, n = self.kinds[dataset_id]
        return rows_for(kind, n)


class FakeClient:
    def __init__(self, **quotes):
        self.datasets = FakeDatasets({"pilot": 10, "bulk": 120, "adapt": 24, "balance": 0.01, **quotes})


# ---------- helpers ----------
def fresh_out():
    d = Path(tempfile.mkdtemp(prefix="bincheck-dryrun-"))
    adaption_run.OUT, adaption_run.LEDGER, adaption_run.START = d, d / "ledger.jsonl", d / "start_balance"
    return d


def use(fake):
    adaption_run.client = lambda: fake
    return fake


def expect_exit(fn, needle):
    try:
        fn()
    except SystemExit as e:
        assert needle in str(e), f"exit message {e!r} lacks {needle!r}"
        return str(e)
    raise AssertionError(f"expected exit with {needle!r}, but it returned")


def last_id(step):
    lines = [json.loads(l) for l in adaption_run.LEDGER.open()]
    return next(l["dataset_id"] for l in reversed(lines) if l["step"] == step and l["dataset_id"] != "pending")


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check_eval(md_path, langs):
    md = md_path.read_text()
    found = set(re.findall(r"^\| (\w\w) \| \d+ \|", md, flags=re.M))
    assert found == set(langs), f"{md_path.name}: language rows {sorted(found)}, expected {sorted(langs)}"
    return md


def step(title):
    print(f"\n=== {title}")


# ---------- the run ----------
def sequence():
    NS = argparse.Namespace
    out = fresh_out()
    fake = use(FakeClient()).datasets
    print("temp out dir:", out)

    step("seed (must leave data/seed.csv and bincheck.html unchanged)")
    files = [ROOT / "data" / "seed.csv", ROOT / "bincheck.html"]
    before = {f: f.read_bytes() for f in files}
    adaption_run.seed(NS(yes=False))
    changed = [f.name for f in files if f.read_bytes() != before[f]]
    for f in files:
        f.write_bytes(before[f])  # never leave the repo dirty
    assert not changed, f"seed changed {changed}"

    step("selftest (adaption_run + eval_rules)")
    saved = adaption_run.OUT, adaption_run.LEDGER, adaption_run.START
    adaption_run.selftest(NS(yes=False))
    adaption_run.OUT, adaption_run.LEDGER, adaption_run.START = saved  # selftest repoints the module globals
    eval_rules.selftest()

    step("quote")
    adaption_run.quote(NS(yes=False))
    assert all(is_est for _, _, is_est in fake.calls), "quote made a non-estimate call"

    step("pilot --yes -> fetch")
    adaption_run.invent(100, False, True, "pilot")
    pid = last_id("pilot")
    adaption_run.fetch(NS(dataset_id=pid, name="pilot"))

    step("upload --yes -> adapt (quote) -> adapt --yes -> fetch")
    adaption_run.upload(NS(yes=True))
    sid = last_id("upload")
    expect_exit(lambda: adaption_run.adapt(NS(dataset_id=sid, yes=False)), "Quote only")
    adaption_run.adapt(NS(dataset_id=sid, yes=True))
    assert last_id("adapt") == sid, "adapt should write to the seed dataset"
    adaption_run.fetch(NS(dataset_id=sid, name="seed"))

    step("bulk --yes -> fetch")
    adaption_run.invent(300, True, True, "bulk")
    bid = last_id("bulk")
    adaption_run.fetch(NS(dataset_id=bid, name="bulk"))

    step("eval_rules on each output")
    for name, langs in [("pilot", ["en"]), ("seed", ["en", "es", "pt", "zh"]), ("bulk", ["en", "es", "pt", "zh"])]:
        eval_rules.main(out / f"{name}.jsonl")
        md = check_eval(out / f"{name}_eval.md", langs)
        assert "score before 6.2, after 8.1" in md, f"{name}_eval.md lacks the Adaption scores"
    spent = adaption_run.spent()
    print(f"ledger total {spent} credits (pilot 10 + adapt 24 + bulk 120)")
    assert spent == 154, spent
    real = [c for c in fake.calls if not c[2]]
    assert [c[0] for c in real] == ["invent", "upload", "adapt", "invent"], real


def proofs():
    NS = argparse.Namespace
    step("proof (a): the 200-credit cap")
    fresh_out()
    fake = use(FakeClient(bulk=201)).datasets
    print(expect_exit(lambda: adaption_run.invent(300, True, True, "bulk"), "Over the cap"))
    fresh_out()
    fake2 = use(FakeClient()).datasets  # ledger already at 150, then the 120-credit bulk
    adaption_run.log("earlier", 150, "x")
    print(expect_exit(lambda: adaption_run.invent(300, True, True, "bulk"), "Over the cap"))
    assert not [c for c in fake.calls + fake2.calls if not c[2]], "a spend call passed the cap"

    step("proof (b): adapt quote of 41")
    fresh_out()
    fake = use(FakeClient(adapt=41)).datasets
    fake.kinds["ds_seed"] = ("seed", 0)
    print(expect_exit(lambda: adaption_run.adapt(NS(dataset_id="ds_seed", yes=True)), "over 40"))
    assert not [c for c in fake.calls if not c[2]], "adapt ran despite the 41 quote"

    step("proof (c): without yes nothing passes the quote")
    out = fresh_out()
    fake = use(FakeClient()).datasets
    fake.kinds["ds_seed"] = ("seed", 0)
    for label, fn in [("pilot", lambda: adaption_run.invent(100, False, False, "pilot")),
                      ("bulk", lambda: adaption_run.invent(300, True, False, "bulk")),
                      ("upload", lambda: adaption_run.upload(NS(yes=False))),
                      ("adapt", lambda: adaption_run.adapt(NS(dataset_id="ds_seed", yes=False)))]:
        msg = expect_exit(fn, "--yes")
        print(f"{label}: {msg}")
    assert not [c for c in fake.calls if not c[2]], f"spend without yes: {fake.calls}"
    assert not (out / "ledger.jsonl").exists(), "ledger written without yes"


def demo():
    step("demo queries: bincheck.html find() under node vs ask.find(), plus the page's own #selftest")
    import ask
    html = (ROOT / "bincheck.html").read_text()
    rules = re.search(r'<script id="rules" type="application/json">(.*?)</script>', html, re.S)[1]
    script = re.search(r"<script>\n(.*?)</script>", html, re.S)[1]
    body = script[:script.index("let lang =")]  # constants, helpers and find(); the rest touches the DOM
    selftest = re.search(r"function selftest\(\) \{.*?\n\}", script, re.S)[0]
    cases = [("greasy pizza box", "R04"), ("bagged recycling", "R17"), ("phone battery", "R18"), ("surfboard", None),
             ("bagged bottles", "choices")]
    js = (f"const E = {{}}, document = {{getElementById: id => E[id] ??= {{textContent: id === 'rules' ? {json.dumps(rules)} : ''}}}};\n"
          f"{body}\n{selftest}\nselftest();\n"
          f"console.log(JSON.stringify({{self: E.out.textContent, ids: {json.dumps([q for q, _ in cases])}.map(q => {{ const m = find(q);"
          " return m ? (m.r ? m.r.id : 'choices') : null; })}));\n")
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
        f.write(js)
    p = subprocess.run(["/usr/bin/node", f.name], capture_output=True, text=True)
    os.unlink(f.name)
    assert p.returncode == 0, f"node failed: {p.stderr.strip()}"
    got = json.loads(p.stdout)
    print(f"bincheck.html #selftest: {got['self']}")
    assert got["self"].startswith("selftest ok"), got["self"]
    py = lambda m: m and (m["r"]["id"] if "r" in m else "choices")
    env = {k: v for k, v in os.environ.items() if k != "ADAPTION_API_KEY"}
    bad = []
    for (q, want), have in zip(cases, got["ids"]):
        ans = subprocess.run([sys.executable, str(ROOT / "ask.py"), q], capture_output=True, text=True, check=True,
                             env=env, cwd=ROOT).stdout.strip()
        mine = py(ask.find(q))
        print(f"{q!r}: page {have} | ask.py {mine} (want {want}) -> {ans[:90]}")
        if not have == mine == want:
            bad.append(f"{q}: page {have}, ask.py {mine}, want {want}")
    assert not bad, "; ".join(bad)


def main():
    try:
        sequence()
        proofs()
        demo()
    except BaseException as e:  # SystemExit from adaption_run counts as a failure here
        import traceback
        traceback.print_exc()
        print(f"DRYRUN FAIL: {type(e).__name__}: {e}")
        return 1
    print("DRYRUN PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
