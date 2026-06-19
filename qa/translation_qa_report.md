# Translation QA report — ES → EN

> Quality review of the **English translation** of the City Hotel cancellations
> repository. Date: 2026-06-18 · Scope: full repo (README, `docs/`, notebooks,
> SQL, charts, `.pptx`, presentation scripts) translated from
> `city-hotel-cancellation-analysis-es`.
>
> Companion to [`docs/portfolio_audit.md`](../docs/portfolio_audit.md), which
> audits the underlying **analysis**. This report covers the **translation**
> only: that meaning, figures, and professionalism survived the ES→EN move with
> nothing lost or drifted.

## Method: 3-layer supervision + automated harness

1. **Layer 1 — translation against a number registry.** Every figure was tied to
   a canonical value recomputed straight from the CSV ([`number_registry.md`](number_registry.md));
   prose is translated, numbers are re-derived, never retyped from the source text.
   A bilingual [`glossary.md`](glossary.md) fixes term and format choices
   (comma→point decimals, "lead time", "Non Refund", etc.).
2. **Layer 2 — automated harness.** [`verify_translation.py`](verify_translation.py)
   runs four gates on every pass (numbers vs CSV, SQL executes + baseline,
   residual Spanish, internal links).
3. **Layer 3 — independent re-verification (this pass).** A fresh recompute of the
   figures from the CSV (not using the repo's own registry builder), an extended
   residual-Spanish sweep covering content the harness does not read (`.pptx`
   text and notebook **outputs**), cross-file coherence, and a visual review of
   all 15 rendered slides.

**Engagement constraint:** translation never changes numbers or analytical logic.
SQL aliases and comments were translated; SQL/Python logic is untouched. Notebook
`03_analyze.ipynb` was re-executed so its output tables render in English.

## Overall verdict

**Translation is complete, faithful, and internally consistent — ship-ready.**
All four automated gates pass; ~50 canonical figures re-derived independently from
the CSV match the registry exactly (one 0.02 pp difference, fully explained below);
no residual Spanish in any shipped file beyond the external live Tableau URL; and
all 15 slides read as idiomatic, recruiter-grade English with correct figures and
English charts. **0 P0, 0 P1.** The remaining items are open questions for Gonzalo
(repo URL, Tableau, `qa/` publishing), not defects.

| Check | Result |
|---|---|
| Numbers reproduce from CSV == registry (gate 1) | ✅ PASS |
| SQL executes + baseline 53,050 / 30.07% (gate 2) | ✅ PASS — 21 statements |
| Residual Spanish in shipped files (gate 3) | ✅ PASS |
| Internal Markdown links (gate 4) | ✅ PASS |
| Independent figure re-derivation (Layer 3) | ✅ 50/51 exact, 1 explained |
| Residual Spanish — extended (`.pptx` + nb outputs) | ✅ 0 hits |
| Spanish-style number formatting | ✅ none in shipped files |
| Cross-file figure coherence | ✅ every headline identical |
| Visual QA — 15/15 slides | ✅ clean |

## Automated harness

`python qa/verify_translation.py` → **ALL 4 GATES PASS.**
Requires `duckdb` + `pandas` (gates 1–2 recompute from the CSV and execute the
`.sql`; gates 3–4 are pure Python). Re-run any time after an edit.

## Independent figure re-derivation (Layer 3)

A standalone script recomputed **51 canonical figures** directly from
`data/clean/hotel_bookings_clean.csv` (City Hotel) — base rate, market segment,
lead-time bands, deposit type, special requests, the highest-risk cross, customer
signals, descriptives, ADR quartiles, and April seasonality — **without** calling
the repo's own registry builder, then diffed against [`number_registry.md`](number_registry.md):

- **50 / 51 match exactly.**
- **1 immaterial, explained difference.** The "safest group" (Rest · lead 0–90) is
  **14.37 %** in the registry/deck vs **14.39 %** on a naive recompute. Cause:
  2 City Hotel rows have a **NULL `market_segment`**; SQL Q15 uses
  `WHERE market_segment IS NOT NULL` and the segment table lists only named
  segments, so both the registry and the slide exclude those 2 rows, while a naive
  "everything ≠ Online TA" includes them. The registry value (**14.37 %, n = 12,747**)
  is the correct, internally consistent one, and the headline **3.1×**
  (44.70 / 14.37) holds. **No change needed.**

## Residual Spanish (Layer 3, extended)

Beyond the harness — which scans `.md` / `.sql` / `.ipynb` **source** — this pass
also scanned content the harness does not:

- **PPTX text:** 136 paragraphs extracted from `City_Hotel_cancellations.pptx` →
  **0 Spanish hits, 0 comma-decimals**.
- **Notebook outputs** (not just source) for 01 / 02 / 03 → **0 Spanish hits**.
- **Number formatting** across all shipped files → no Spanish-style comma decimals.
  (The only two matches are the intentionally bilingual `qa/glossary.md` and a
  slide-list in `qa/TRANSLATION_STATUS.md` — neither ships in the portfolio.)

The live Tableau dashboard has been rebuilt in English and published at the EN URL (`City_Hotel_Cancellation_Factors/CancellationFactors`). No Spanish remains in any shipped file.

## Cross-file figure coherence (Layer 3)

Each headline figure was grepped across `README.md`, `docs/business_task.md`,
`docs/portfolio_audit.md`, `presentation/presentation_script.md`,
`presentation/tableau_plan.md`, `qa/number_registry.md`, and `sql/04_analyze.sql`.
All consistent, no conflicting versions: **30.07 %**, **53,050**, **36.10 %**,
**79 %** (78.62), lead-time bands **10.51 → 44.87**, **97.16 %**, **44.70 %**,
**14.37 %**, **38.36 %**, **80.35 %**, **26 months**.

## Visual QA — all 15 slides

Rendered slides 01–15 were inspected one by one. All text is English; all six
charts are English with correct values; the footer
"City Hotel · 53,050 bookings · 30.07% cancellation" appears on every content
slide. **No P0/P1 issues on any slide.**

After Gonzalo's design review (2026-06-18) the six charts were restyled to match
the Spanish deck exactly (see *Post-review revisions* below): minimalist — no
axis titles, no numeric scale — with the **risk matrix on an orange sequential
scale** (orange = risk, consistent with the deck's orange callouts) and the
special-requests chart back to **horizontal** bars.

## Findings

Legend: ✅ done · 🔧 your call · 💡 optional.

### P0 — none.
### P1 — none.

### P2 / open items (for Gonzalo — questions, not errors)

| ID | Item | Status |
|---|---|---|
| T-1 | Slide 15 repository URL `github.com/GonzaloData/city-hotel-cancellation-analysis-en`. | ✅ Confirmed correct by Gonzalo (2026-06-18). |
| T-2 | The live Tableau dashboard is still in Spanish (external resource). | 💡 Optional EN rebuild; `presentation/tableau_plan.md` is the EN spec. |
| T-3 | `qa/` is translation-supervision scaffolding: it is **not** listed in the README structure and the `-es` repo has none. | 🔧 Decide whether to publish `qa/` or keep it local before pushing. |
| T-4 | The `-en` folder has no git history (fresh copy). | 🔧 Gonzalo runs `git init` and pushes. |

### Cosmetic — fixed this pass

| ID | Item | Status |
|---|---|---|
| T-5 | `README.md` used Spanish-style em-dashes (`—text—`) around a clause. | ✅ Reworded to spaced English em-dashes. |

## Post-review revisions (2026-06-18)

Applied after Gonzalo's design review of the rendered deck:

1. **Risk matrix (slide 10) → orange.** Switched from teal to an orange sequential
   scale to match the Spanish deck and the deck's "orange = risk" logic (the 44.70 %
   box, the slide-7/11 callouts). Values unchanged.
2. **Special requests (slide 9) → horizontal.** Reverted to horizontal bars (0 on
   top), matching the Spanish deck.
3. **Minimalist axes across all 6 charts.** Removed redundant axis titles and the
   numeric scale; the data label on each bar plus the headline carry the message.
   This brings the English charts in line with the Spanish deck's style. The Spanish
   deck already followed this style, so it was **left untouched** (no need to
   regenerate a published deck).
4. **Slide 15 links unified.** The GitHub repository URL is now the same teal
   (`0E7C7B`), underlined, and a real hyperlink — matching the Tableau link.
5. `qa/build_charts.py` updated so a re-run reproduces these final charts.

## What's solid (don't break)

- **Numbers:** 100 % reproducible from the CSV; figure→query traceability preserved.
- **Logic untouched:** only comments, SQL aliases, and markdown were translated;
  notebook 03 was re-executed for English output tables.
- **Charts** regenerated in English from the data (not image-edited).
- **Idiomatic, recruiter-grade English** throughout; the association ≠ causation
  framing (the project's best asset) is intact.

## Files in this QA system

- This report — `qa/translation_qa_report.md`
- Harness — `qa/verify_translation.py`
- Registry — `qa/number_registry.md` / `.json`, built by `qa/build_number_registry.py`
- Glossary — `qa/glossary.md`
- Chart builder — `qa/build_charts.py`
- Resume guide — `qa/TRANSLATION_STATUS.md`
