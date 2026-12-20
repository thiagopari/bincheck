"""Rule-agreement check for BinCheck data against the Boston rule table (data/rules.tsv).

  python eval_rules.py out/NAME.jsonl     # writes out/NAME_eval.md
  python eval_rules.py --selftest         # every seed row must match its own rule

Expected stream: the rule whose question text or item keyword is in the English prompt;
translated rows inherit it from their source row via the join column (JOIN_COLS).
No language or join column it knows: exits with "columns seen: ..." rather than guess.
Answered stream: the stream term that appears first in the completion, skipping negated hits.
"""
import csv, json, random, re, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RULES = list(csv.DictReader((ROOT / "data" / "rules.tsv").open(), delimiter="\t"))

# Shortcut: keyword heuristic. Unmatched rows count as "unclassified" and the spot-check sample
# covers the rest; switch to an LLM judge if unclassified stays above ~20%.
TERMS = {
    "recycling": "blue recycling cart|recycling cart|blue cart|blue bin|recycling bin|recycling|recyclable|reciclaje|reciclable|contenedor azul|carrito azul|reciclagem|reciclável|carrinho azul|lixeira azul|回收",
    "trash": "trash|garbage|basura|lixo comum|lixo|垃圾",
    "store_dropoff": "store bag drop-off|store drop-off|grocery|retail store|tienda|supermercado|loja|mercado|超市|商店",
    "zero_waste_day": "zero waste day|hazardous|retailer|residuos peligrosos|peligros|perigos|零废弃|零垃圾|危险",
    "special_pickup": "special item pickup|special pickup|special collection|recogida especial|recolección especial|coleta especial|recolha especial|特殊物品|特殊收集|特别收集",
    "scrap_yard": "scrap|chatarra|sucata|ferro-velho|废金属|废品",
    "donate": "donat|clothing drop|drop box|reuse|donar|donación|reutiliz|doar|doação|捐|旧衣",
    "food_waste": "food waste|project oscar|proyecto oscar|projeto oscar|compost|residuos de comida|residuos orgánicos|resíduos alimentares|restos de comida|厨余|食物垃圾|堆肥",
}
# Shortcut: SDK 0.20.0 doesn't name the download columns; the first names are our guess, the rest likely variants.
LANG_COLS = ("target_language_code", "target_language", "language_code", "language", "lang", "locale")
JOIN_COLS = ("translation_join_id", "translation_id", "join_id", "source_row_id", "source_id", "original_row_id", "parent_id")
NEG = re.compile(r"(?:(?:\b(?:not|no|never|não|nunca)\b|n't)\W{0,3}(?:\w+\W+){0,3}\w*|[不非]\w*)$")  # CJK: same clause only


def answered(text):
    t, best = text.lower(), None
    # Adaption's invent often opens by echoing our prompt's stream list ("Allowed waste streams: blue recycling cart,
    # trash, ..."); the answer follows on the next lines. A one-stream header ("...: trash") is the answer, so it stays.
    t = re.sub(r"^allowed waste streams?:[^\n]*,[^\n]*,[^\n]*\n", "", t)
    for stream, terms in TERMS.items():
        for term in terms.split("|"):
            for m in re.finditer(re.escape(term), t):
                if NEG.search(t[max(0, m.start() - 25):m.start()]):
                    continue
                key = (m.start(), -len(term))
                if best is None or key < best[0]:
                    best = (key, stream)
                break
    return best[1] if best else None


def expected(prompt):
    p = prompt.lower()
    for r in RULES:
        if p.strip() in (r["q1"].lower(), r["q2"].lower()):
            return r["stream"]
    hits = [(len(k), r["stream"]) for r in RULES for k in r["items"].split("|") if re.search(rf"\b{re.escape(k)}", p)]
    return max(hits)[1] if hits else None


def pick(row, *cols):
    return next((row[c] for c in cols if row.get(c)), "")


def score(rows):
    seen = sorted({k for r in rows for k in r})
    lc = next((c for c in LANG_COLS if c in seen), None)
    jc = next((c for c in JOIN_COLS if c in seen), None)
    src = {}
    for r in rows:
        lang = str(r.get(lc) or "original")[:2] if lc else "en"
        r["_lang"] = "en" if lang == "or" else lang
        if r["_lang"] == "en":
            r["_exp"] = expected(pick(r, "original_prompt", "prompt", "enhanced_prompt"))
            src[r.get(jc)] = r["_exp"]
    # Adaption's downloads (Dec 5) have no join column and shuffle rows. Adapt rows keep the seed's rule answer, translated,
    # in `completion`: its stream is the expected one. Invent rows have none, so `prompt_en` (the question machine-translated
    # back to English, added before this check) is matched to a rule like an English question. Shortcut: misses rows whose
    # translated answer names no stream keyword, and trusts the back-translation; a real join id would be exact.
    tr_exp = lc and not jc and all(r.get("completion") or r.get("prompt_en") for r in rows if r["_lang"] != "en")
    if (lc and not jc and not tr_exp and any(r["_lang"] != "en" for r in rows)) or (not lc and any(re.search("[\u4e00-\u9fff]", str(r)) for r in rows)):
        sys.exit(f"eval_rules: no {'join' if lc else 'language'} column it knows, so translated rows can't be scored. "
                 f"columns seen: {', '.join(seen)}. Add the right name to {'JOIN_COLS' if lc else 'LANG_COLS'}; don't re-spend.")
    for r in rows:
        if r["_lang"] != "en":
            r["_exp"] = (expected(r["prompt_en"]) if r.get("prompt_en") else answered(r["completion"])) if tr_exp else src.get(r.get(jc))
        r["_ans"] = answered(pick(r, "enhanced_completion", "completion", "original_completion"))
        r["_before"] = answered(r["original_completion"]) if r.get("original_completion") else None
    return rows


def table(rows):
    by = defaultdict(list)
    for r in rows:
        by[r["_lang"]].append(r)
    out = ["| Lang | Rows | With a rule | Agree (after) | Agree (seed before) | Unclassified |", "|---|---|---|---|---|---|"]
    for lang, rs in sorted(by.items()):
        ruled = [r for r in rs if r["_exp"]]
        pct = lambda n: f"{100 * n / len(ruled):.0f}%" if ruled else "–"
        before = [r for r in ruled if r.get("original_completion")]
        out.append(f"| {lang} | {len(rs)} | {len(ruled)} | {pct(sum(r['_ans'] == r['_exp'] for r in ruled))} | "
                   f"{pct(sum(r['_before'] == r['_exp'] for r in before)) if before else '–'} | "
                   f"{sum(r['_ans'] is None for r in rs)} |")
    return out, by


def main(path):
    path = Path(path)
    rows = [json.loads(l) for l in path.open()] if path.suffix == ".jsonl" else list(csv.DictReader(path.open()))
    print("columns seen:", ", ".join(sorted({k for r in rows for k in r})))
    lines, by = table(score(rows))
    ev = path.with_name(path.stem + "_evaluation.json")
    md = [f"# Rule check: {path.name}", ""]
    if ev.exists():
        q = json.loads(ev.read_text()).get("quality") or {}
        md += [f"Adaption evaluation: score before {q.get('score_before')}, after {q.get('score_after')}, "
               f"improvement {q.get('improvement_percent')}%", ""]
    md += lines + ["", "## Spot check (10 random rows per language; mark wrong answers by hand)"]
    rnd = random.Random(5)
    for lang, rs in sorted(by.items()):
        md.append(f"\n### {lang}")
        for r in rnd.sample(rs, min(10, len(rs))):
            md.append(f"- **expected {r['_exp']} / answered {r['_ans']}**: {pick(r, 'enhanced_prompt', 'original_prompt', 'prompt')[:160]} → "
                      f"{pick(r, 'enhanced_completion', 'completion', 'original_completion')[:220]}")
    # Publish filter (Dec 5): keep rows that agree with their rule or have none; mismatches stay out of the HF data.
    kept = [{k: v for k, v in r.items() if not k.startswith("_")} for rs in by.values() for r in rs if not r["_exp"] or r["_ans"] == r["_exp"]]
    n = sum(map(len, by.values()))
    md.insert(len(lines) + 2 + 2 * ev.exists(), f"\nPublish filter: kept {len(kept)} of {n} rows (agree with their rule or have none); "
              f"dropped {n - len(kept)} rule mismatches.")
    path.with_name(path.stem + "_kept.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in kept))
    out = path.with_name(path.stem + "_eval.md")
    out.write_text("\n".join(md) + "\n")
    print("\n".join(lines) + f"\nkept {len(kept)} of {n}, dropped {n - len(kept)} -> {path.stem}_kept.jsonl\n-> {out}")


def selftest():
    rows = score([{"prompt": q, "completion": r["answer"]} for r in RULES for q in (r["q1"], r["q2"])])
    bad = [(r["prompt"], r["_exp"], r["_ans"]) for r in rows if not r["_exp"] or r["_ans"] != r["_exp"]]
    assert not bad, bad
    assert answered("Black plastic isn't recyclable; put it in the trash.") == "trash"
    assert answered("Contenedor azul de reciclaje. Enjuágalo.") == "recycling"
    assert answered("请把它放进厨余垃圾桶。") == "food_waste"
    assert answered("Leftover noodles go in the food waste bin.") == "food_waste"
    assert answered("塑料袋不能放进回收桶，请带到超市。") == "store_dropoff"
    assert answered("Allowed waste streams: blue recycling cart, trash, store bag drop-off, food waste bin\nPut the grounds in the food waste bin.") == "food_waste"
    assert answered("Allowed waste streams: trash\nFoil with food on it can't be recycled.") == "trash"
    alt = score([{"prompt": "greasy pizza box", "completion": "Blue recycling cart.", "language": None, "source_row_id": 7},
                 {"prompt": "¿Caja de pizza?", "completion": "Contenedor azul de reciclaje.", "language": "es", "source_row_id": 7}])
    assert [(r["_lang"], r["_exp"], r["_ans"]) for r in alt] == [("en", "recycling", "recycling"), ("es", "recycling", "recycling")], alt
    nojoin = score([{"prompt": "¿Caja de pizza?", "completion": "Contenedor azul de reciclaje.", "enhanced_completion": "A la basura.", "target_language_code": "es"}])
    assert (nojoin[0]["_exp"], nojoin[0]["_ans"]) == ("recycling", "trash"), nojoin
    inv = score([{"enhanced_prompt": "披萨盒放哪里？", "enhanced_completion": "放入蓝色回收桶。", "prompt_en": "Where does a pizza box go?", "target_language_code": "zh-Hans"}])
    assert (inv[0]["_lang"], inv[0]["_exp"], inv[0]["_ans"]) == ("zh", "recycling", "recycling"), inv
    try:
        score([{"prompt": "披萨盒放哪里？", "completion": "回收", "lingua": "zh"}])
        raise AssertionError("no language column should stop")
    except SystemExit as e:
        assert "columns seen: completion, lingua, prompt" in str(e), e
    print(f"selftest ok: {len(rows)} seed rows all match their rule; alternative column names and the no-language stop work")


if __name__ == "__main__":
    selftest() if sys.argv[1:] == ["--selftest"] else main(sys.argv[1])
