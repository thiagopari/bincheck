# BinCheck: Boston waste sorting

Type a household item and BinCheck gives you the City of Boston stream it belongs in, a one-line reason and the prep step.
The interface labels and stream names are in English, Spanish, Portuguese and Chinese. You type the item in English, and the reason and prep come back in English.
Every answer links to the boston.gov page its rule comes from. If there is no rule for an item, BinCheck says so and links to boston.gov instead of guessing.
Built for Arbiter Hacks, Theme track "Rethinking Waste".

## Quick start
- Open `bincheck.html` in any browser. It is one offline file: no server, no account, no tracking.
- Open `bincheck.html#selftest` to check that every rule's example questions and keywords match their rule.
- Command line: `python ask.py "greasy pizza box"` uses the same matcher over `data/rules.tsv`.

## Files
| File | What |
|---|---|
| `data/rules.tsv` | 36 rules (item → stream, reason, prep, two sample questions), each citing its boston.gov source (`src`) |
| `data/seed.csv` | 72 seed Q&A rows built from the rules (`python adaption_run.py seed`, which also re-embeds the rules in the page) |
| `bincheck.html` | The answer page |
| `ask.py` | Command-line answers, a Python port of the page's matcher |
| `adaption_run.py` | Adaption steps: quote, pilot, upload, adapt, bulk, fetch. Spending steps need `--yes` and stop at 200 credits |
| `eval_rules.py` | Rule check per language: does the answer name the stream Boston's rule gives? |
| `dryrun.py` | Offline rehearsal of the whole Adaption sequence against a fake client |
| `hf/` | The published dataset card, data and rule-check reports |

## Offline checks (no key, no network)
```bash
python adaption_run.py selftest   # the 200-credit cap stops on the ledger and on the balance drop
python eval_rules.py --selftest   # all 72 seed rows match their own rule
python dryrun.py                  # full sequence against a fake client; last line: DRYRUN PASS
```

## How the dataset was built and checked
1. **Seed:** the 72 seed rows were uploaded to Adaption and run through `adapt`, which improved them and translated them into Spanish, Portuguese and Chinese, with hallucination mitigation on.
2. **More questions:** `invent` wrote 1,200 resident-style questions across the four languages (300 per language). After a 100-row English pilot, the prompt quotes four Boston rules word for word from `data/rules.tsv`.
3. **Scores:** Adaption's evaluation scored the seed 6.0 (C) before and 7.4 (B) after; the invented bulk set scored 5.9.
4. **Rule check (`eval_rules.py`):** each row's question is matched to a rule and the stream its answer names is compared with that rule, skipping negated mentions such as "never in the trash". Translated invented questions are back-translated to English only to find their rule.

| Rule agreement | EN | ES | PT | ZH |
|---|---|---|---|---|
| Seed | 44% | 47% | 47% | 43% |
| Bulk | 88% | 87% | 83% | 87% |

5. **Publishing:** only rows that agree with their rule (or match none) are kept: 139 of 288 seed rows and 1,062 of 1,200 bulk rows. Rows with phone numbers, emails or street addresses not on boston.gov were dropped (29 rows: 9 seed, 20 bulk), leaving 1,172 published rows (130 seed + 1,042 bulk).

Total spend was 133 credits (pilot 10, adapt 3, bulk 120).

## Key setup (only for the live Adaption steps)
Set `ADAPTION_API_KEY` in your environment. Never print or commit it. Every step that spends or uploads prints a quote first and needs `--yes`.

## Sources
City of Boston public pages, fetched Dec 3 2026 (the `src` key in `data/rules.tsv`):
[Recycling](https://www.boston.gov/departments/public-works/recycling-boston) ·
[Food waste](https://www.boston.gov/trash-and-recycling/food-waste) ·
[Special collection items](https://www.boston.gov/trash-and-recycling/special-collection-items) ·
[Zero Waste Days](https://www.boston.gov/trash-and-recycling/zero-waste-boston/zero-waste-days)

## Dataset and licence
- Dataset: https://huggingface.co/datasets/thiagopari/bincheck-boston-waste-sorting (Q&A in English, Spanish, Portuguese and Chinese).
- Licence: the dataset is CC BY 4.0. Data made with [Adaption](https://adaptionlabs.ai) Adaptive Data.
