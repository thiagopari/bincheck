"""BinCheck answer step (text), same matcher as bincheck.html:  python ask.py "greasy pizza box" """
import csv, re, sys
from pathlib import Path

RULES = [{**r, "items": r["items"].split("|")}
         for r in csv.DictReader((Path(__file__).resolve().parent / "data" / "rules.tsv").open(), delimiter="\t")]
RECYCLING = "https://www.boston.gov/departments/public-works/recycling-boston"

# Line-for-line port of find() in bincheck.html (dryrun.py checks they agree). Change both together.
STOP = set("the and for with what where does can could should into this that from have old some your our put goes".split())
words = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if len(w) > 2 and w not in STOP]


def same(a, b):
    x, y = (a, b) if len(a) < len(b) else (b, a)
    return y.startswith(x[:5])


def find(q):
    """{'r': rule, 'k': item} | {'r', 'k', 'fuzzy': True} | {'choices': [...]} | None, as in the page."""
    p = q.lower().strip()
    if not p:
        return None
    best = None
    for r in RULES:
        if p in (r["q1"].lower(), r["q2"].lower()):
            return {"r": r, "k": None}
        for k in r["items"]:
            if re.search(r"\b" + re.escape(k), p, re.A) and (not best or len(k) > len(best["k"])):
                best = {"r": r, "k": k}
    if best:
        return best
    qw = words(p)
    hit = lambda s: any(same(w, x) for w in qw for x in words(s))
    scored = [{"r": r, "k": next((k for k in r["items"] if hit(k)), None),
               "n": sum(2 if any(same(w, x) for x in words(" ".join(r["items"]))) else
                        1 if any(same(w, x) for x in words(r["q1"] + " " + r["q2"])) else 0 for w in qw)}
              for r in RULES]
    scored = sorted((x for x in scored if x["n"]), key=lambda x: -x["n"])
    if not scored:
        return None
    top = [x for x in scored if x["n"] == scored[0]["n"]]
    return {"choices": top[:6]} if len(top) > 1 else {**top[0], "fuzzy": True}


if __name__ == "__main__":
    m = find(" ".join(sys.argv[1:]))
    if not m:
        print(f"No rule for that item yet. Check boston.gov's recycling guide: {RECYCLING}")
    elif "choices" in m:
        print("Which one do you mean? " + " / ".join(c["k"] or c["r"]["items"][0] for c in m["choices"]))
    else:
        print(m["r"]["answer"])
