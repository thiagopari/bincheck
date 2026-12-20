---
license: cc-by-4.0
language: [en, es, pt, zh]
task_categories: [text-generation, question-answering]
tags: [recycling, waste-sorting, boston, multilingual, synthetic, adaption]
pretty_name: BinCheck Boston Waste Sorting (multilingual)
size_categories: [1K<n<10K]
---
# BinCheck Boston Waste Sorting

Synthetic questions of the kind residents ask about getting rid of household items in Boston, MA, answered with the City of Boston stream
(blue recycling cart, trash, store bag drop-off, Zero Waste Day, special item pickup, scrap metal yard, donation, food waste bin),
a one-line reason and a prep step. English, Spanish, Portuguese and Chinese.

Built for BinCheck (Arbiter Hacks entry). **Data made with [Adaption](https://adaptionlabs.ai) Adaptive Data**:
`invent` for new rows, `adapt` on our 72-row seed with hallucination mitigation on, and `translate` to es/pt/zh.

## Sources
The 72-row seed and the 36-rule table come from the City of Boston's public pages, fetched Dec 3 2026:
[Recycling](https://www.boston.gov/departments/public-works/recycling-boston),
[Food waste](https://www.boston.gov/trash-and-recycling/food-waste),
[Special collection items](https://www.boston.gov/trash-and-recycling/special-collection-items),
[Zero Waste Days](https://www.boston.gov/trash-and-recycling/zero-waste-boston/zero-waste-days).

The invented rows do not come from these pages: Adaption wrote them from a one-paragraph task description (for `bulk.jsonl`, plus
four rules quoted from `data/rules.tsv`).
The rule check below is how we test them against the pages.

## Contents
Only rows that agree with their Boston rule, or match no rule, are published. Rule mismatches are dropped.
- `data/seed.jsonl`, seed adapt: 72 rows × 4 languages = 288 rows; 149 rule mismatches dropped, **130 published**.
- `data/bulk.jsonl`, invent: 300 rows × 4 languages = 1,200 rows; 138 rule mismatches dropped, **1,042 published**.
- Rows with contact details not on boston.gov were also dropped: 9 seed, 20 bulk (unverified phone numbers, emails and street addresses).
- A 100-row English pilot tested the pipeline and is not included. Its answers agreed with the rules on 54% of 52 checkable
  rows (unfiltered): all 14 greasy pizza-box answers said trash, but Boston takes pizza boxes in the blue recycling cart.
  So the invent prompt for `bulk.jsonl` quotes rules R01, R03, R04 and R08 word for word from `data/rules.tsv`.
- `seed_eval.md`, `bulk_eval.md`: the per-language rule check, with a 10-row spot check per language.

## Quality
| Set | Rows | Rows with a rule | Adaption score before → after | Rule agreement (EN / ES / PT / ZH) |
|---|---|---|---|---|
| Seed adapt | 288 | 272 | 6.0 → 7.4 | 44 / 47 / 47 / 43% |
| Invent | 1,200 | 1,016 | 6.0 → 5.9 | 88 / 87 / 83 / 87% |

Rule agreement is measured only on rows whose question matches one of the 36 rules by keyword ("rows with a rule").
It is the share of those rows whose answered stream matches the boston.gov rule for that item (`eval_rules.py`).
Adaption's download has no id linking a translated seed row to its English source, so each translated seed row is scored
against the translated Boston answer it carries (`completion`). Invented rows have no source text, so each translated invented question was machine-translated back to English (an open model through our `llm` helper) only to find its rule; the back-translation is not published.
Rows with no matching rule can't be checked this way; they are kept and spot-checked (10 rows per language, see *_eval.md).

**What the check found.** Adaption's quality score for the seed went from 6.0 to 7.4, but rule agreement is only 43–47% per language.
`adapt` turned the short Boston answers into ~2,250-character generic text that often drops Boston's own streams (Zero Waste Day,
special item pickup). On the invent set, whose prompt quotes four Boston rules, the score barely moved (6.0 → 5.9) while
rule agreement reached 86% (878 of 1,016 checkable rows). A higher quality score is not the same as being right about local rules; that gap is why the rule check
exists. The exact rules are in `data/rules.tsv`.

## Limits
Rules as of December 2026 and Boston only; generated text can be wrong. Check boston.gov before relying on an answer.
