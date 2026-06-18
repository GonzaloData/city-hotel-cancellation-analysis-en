# Portfolio audit — City Hotel (cancellations)

> Quality review of the repository for presenting it as a portfolio project.
> Date: 2026-06-18 · Scope: repo + presentation (.pptx + charts) + notebooks + Tableau dashboard.

## Method: 3-layer self-review system

1. **Layer 1 — independent audit:** five specialized reviews in parallel, blind to one another — (1) technical/figures/reproducibility, (2) narrative and business, (3) documentation and professionalism, (4) legal and licensing, (5) visual presentation.
2. **Layer 2 — consolidation:** cross-checking the five reports + an independent DuckDB verification, resolving contradictions and prioritizing (P0/P1/P2).
3. **Layer 3 — independent re-verification:** a different reviewer checks the already-corrected repo from scratch (ensuring no figure is left inconsistent and that the fixes introduce no new errors).

Engagement constraint: **the Python code and SQL logic are not modified.** Fixes are limited to documentation, presentation, figure consistency, and legal cleanup/hygiene. The only exception was **repairing one truncated line** in the `.sql` file (with explicit authorization), without changing logic.

## Overall verdict

A **solid project, above the average capstone**. The arithmetic is 100% reliable: the ~35 figures cited across documentation, presentation, and notebooks **reproduce exactly** against the CSV (verified with DuckDB). The methodological rigor (association/causation distinction, *data leakage* control, baseline always visible) stands out. The defects were ones of **documentation consistency, hygiene, and one truncated `.sql` file**, not of analysis.

| Dimension | Score (layer 1) | Status after fixes |
|---|---|---|
| Technical / figures / reproducibility | 8.5/10 | `.sql` P0 fixed → runs end to end |
| Narrative and business | 8/10 | causal language fixed; € at risk improvement pending (optional) |
| Documentation and professionalism | 8.5/10 | junk file removed; consistency unified |
| Legal and licensing | 8.5/10 | CC BY 4.0 "changes" declared; dual license made explicit |
| Visual presentation | 8.5/10 | figures correct; chart redesign pending (optional) |

## Figure verification (DuckDB over `data/clean/`, filtered to City Hotel)

Base: City Hotel = **53,050** bookings, cancellation **30.07%**. All of the following reproduce exactly: Online TA 36.10% (n=34,743), Rest 18.62%, Online TA = 79% of cancellations (78.62% rounded) with 65% of volume; lead-time bands 10.51 / 27.86 / 33.17 / 36.72 / 44.87%; deposit Non Refund 97.16% (n=844), No Deposit 28.98% (n=52,191); median lead by deposit 198.5 / 52 / 49 d; special requests 0 = 38.36% (49% of volume, 63% of cancellations) vs. 1+ = 21.99%; cross Online TA·>90 = 44.70% (n=12,122) vs. Rest·0–90 = 14.37% (n=12,747); risk profile 23% of volume / 34% of cancellations (5,419/15,953); previous cancellation = 1 → 80.35%; repeat guest 11.35% (n=1,656). **0 incorrect figures.**

## Findings and status

Legend: ✅ fixed · 🔧 pending (you / it's code) · 💡 optional improvement.

### P0

| ID | Finding | Status |
|---|---|---|
| P0-1 | `sql/04_analyze.sql` truncated on the last line (`ORDER BY cancel_r`) → `duckdb < sql/04_analyze.sql` failed with a *BinderException*. It contradicted the file's own header and the README's reproduction instructions. | ✅ Line restored to `ORDER BY cancel_rate_pct DESC;` (copied from notebook 03). Verified: the file runs from Q0 to Q15 without error. |
| P0-2 | `_probe_root.txt` (junk file, "probe" content) version-controlled in the root. | ✅ Removed. |
| P0-3 | CC BY 4.0: no notice declared that the redistributed CSV is a **modified** version of the original (a formal requirement of the license). | ✅ Declared in README, `LICENSE`, `data/raw/README.md`, and the new `data/clean/README.md`. |

### P1

| ID | Finding | Status |
|---|---|---|
| P1-1 | Inconsistent period: `data_dictionary` said "01/07/2015 – 14/09/2017" (mixing arrival date with `reservation_status_date`); the rest of the project says "Jul 2015 – Aug 2017". Verified: City arrivals = Jul 2015 – Aug 2017; `reservation_status_date` = Oct 2014 – Sep 2017. | ✅ Dictionary broken out into two labeled ranges. |
| P1-2 | `data_dictionary` described the `company` column (removed in cleaning) and listed nulls in the "raw" state without labeling the stage → it described a different dataset than the actual CSV. | ✅ Scope note added (original schema vs. clean CSV); `company` marked as removed; missing-values section labeled as the original state. |
| P1-3 | Causal language inconsistent with the "association ≠ causation" thesis: "Does the deposit **reduce** cancellations?" (business_task and notebook 03). | ✅ Reworded to "Is deposit type **associated** with cancellation?" in `business_task.md` and in the notebook 03 markdown cell (without touching code). |
| P1-4 | Missing license attribution **alongside the data** (`data/clean/`). | ✅ Created `data/clean/README.md` with CC BY 4.0 attribution, changes, contents, and a privacy note. |
| P1-5 | `requirements.txt` did not declare `jinja2` (used by `pandas .style` when rendering tables in the notebooks). | ✅ Added `jinja2` to `requirements.txt`. |

### P2

| ID | Finding | Status |
|---|---|---|
| P2-1 | Inconsistent query count: README "18 queries" vs. business_task "Q1–Q15". | ✅ Unified to "18 queries (Q0–Q15, with sub-analyses Q8b and Q13b)" in both. |
| P2-2 | `sql/04_analyze.sql` comments without accents (unlike the `.md` files) and a reference to a nonexistent "Q9b". | ✅ Comments accented (comments only, logic untouched) and the "Q9b" reference corrected → **Q8b** (the sub-query supporting the selection reading, together with Q9). Verified: the `.sql` still runs end to end. |
| P2-3 | Charts: `risk_matrix.png` uses the wrong palette (orange gradient instead of teal+gray) and is visually missing the 4th cell; the horizontal bars (`segment`, `deposit`, `special_requests`, `lead_time_by_deposit`) come out with a squashed aspect ratio. The **figures are correct**; it's design. | 🔧 Flagged. I can regenerate them on request. |
| P2-4 | `data/clean/hotel_bookings_clean.csv` shows as uncommitted in `git status`; commit `8cf8088` has a typo ("Pepared public Repo"). | 🔧 Flagged (a git decision for you). |

### High-impact optional improvements

| ID | Improvement | Status |
|---|---|---|
| M-1 | Quantify the **€ at risk** of the actionable segment (you have `adr` for an illustrative estimate) — this is what most raises a recruiter's perception. | 💡 Recommended. |
| M-2 | Add a "Query" column to the guiding questions and a mini question→finding→slide→recommendation map (Ask→Act traceability at a glance). | 💡 Recommended. |

## Changes applied (summary)

1. **Removed** `_probe_root.txt`.
2. **`sql/04_analyze.sql`** — restored the truncated last line (runs end to end). *Only SQL change, authorized; logic untouched.*
3. **`docs/data_dictionary.md`** — scope note (original vs. clean), period broken out, `company` marked as removed, missing-values section labeled as the original state.
4. **`docs/business_task.md`** — Question 4 reworded to association; query count unified.
5. **`README.md`** — "modified version" note, unified count, and a new **License** section (MIT code / CC BY 4.0 data).
6. **`LICENSE`** — data note reinforced (modified version + statement of changes).
7. **`data/raw/README.md`** — "Changes from the original (CC BY 4.0)" section.
8. **`data/clean/README.md`** — *new*: CC BY 4.0 attribution alongside the data, changes, contents (the two hotels), and privacy.
9. **`notebooks/03_analyze.ipynb`** — only the Question 4 markdown cell (without touching any code cell).
10. **`requirements.txt`** — added `jinja2` (used by `pandas .style`).
11. **`sql/04_analyze.sql`** — comments accented and the "Q9b" reference → "Q8b" (comments only; logic unchanged; verified to run end to end).

## What was already good (don't break)

- Full accuracy of the figures and figure→query traceability.
- *Data leakage* control (`reservation_status`/`_date` excluded as predictors).
- Association/causation distinction (debunking the "97% of Non Refund" as selection is the project's best asset).
- Cleaning changelog with 14 documented transformations; ROCCC assessment.
- Scannable, complete README; internal links unbroken; correct academic citation (DOI verified).
- Presentation consistent with the script (15/15 slides) and free of copyrighted third-party assets.
