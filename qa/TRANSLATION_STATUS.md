# Translation status — ES → EN (resume guide)

> Working copy: `C:\Users\Lenovo\Desktop\Proyectos\city-hotel-cancellation-analysis-en`
> Source (untouched): `...\city-hotel-cancellation-analysis-es`
> Last updated: 2026-06-18. Resume by reading this file first.

## Locked decisions (do not re-ask)
- Full depth: SQL aliases translated + notebook 03 re-run for English outputs.
- Charts regenerated in English from the CSV (matplotlib).
- Folder name: `city-hotel-cancellation-analysis-en`, clean copy, NO git history.
- Audit doc translated (docs/portfolio_audit.md); Tableau dashboard treated as
  external (tableau_plan.md is the EN spec; live viz rebuild is Gonzalo's).

## DONE (verified)
- Clean copy created (24 files, no .git, CSV+PPTX checksums identical to source).
- qa/ supervision system: build_number_registry.py, number_registry.json/.md,
  glossary.md, build_charts.py, verify_translation.py.
  -> `python qa/verify_translation.py` = ALL 4 GATES PASS
     (numbers==CSV, SQL runs & baseline 53,050/30.07%, no residual Spanish, links resolve).
- Docs translated: README.md, docs/business_task.md, docs/data_dictionary.md,
  docs/changelog.md, data/clean/README.md, data/raw/README.md, LICENSE (data note),
  requirements.txt, .gitignore, docs/portfolio_audit.md (renamed from
  auditoria_portafolio.md; old deleted).
- SQL: sql/04_analyze.sql fully translated (comments + aliases), runs, reproduces.
- Notebooks 01/02/03: markdown + comments + prints translated. 03 re-executed ->
  English output tables (mean/median/cancellations/bookings/lead_time_band...),
  0 errors. 01/02 NOT re-run (need raw CSV, absent) but their cached outputs are
  Spanish-free (verified).
- Charts: 6 EN PNGs at 1.83 aspect (segment, lead_time, deposit,
  lead_time_by_deposit, special_requests, risk_matrix). Old ES PNGs deleted.
- PPTX: presentation/City_Hotel_cancellations.pptx (renamed; old deleted).
  104 paragraphs translated (formatting preserved), 6 charts swapped, footer EN.
  Visually QA'd slides 1,5,8,10,12 = clean. Only Spanish left = live Tableau URL (OK).
- Coherence fix: Online TA = 78.62% of all cancellations (SQL Q6 denominator =
  all 15,953 city cancellations; headline 79%). Registry aligned to 78.62.
  Notebook "(2 / 4)" NaN counts confirmed correct at CITY level (changelog "5" is dataset-wide).
- presentation_script.md (renamed from guion_presentacion.md) + tableau_plan.md translated.

## COMPLETED 2026-06-18 — all steps below are DONE

Layer-3 QA closed: harness 4/4 gates pass; 51 figures re-derived independently from
the CSV (50 exact + 1 explained — 2 NULL-`market_segment` rows that Q15 excludes via
`WHERE market_segment IS NOT NULL`, hence 14.37% not 14.39%); 0 residual Spanish incl.
`.pptx` text (136 paragraphs) and notebook outputs; cross-file coherent; 15/15 slides
clean (risk matrix has its 4 cells). Report written: `qa/translation_qa_report.md`.
Render artifacts DELETED (slide-*.jpg, .pdf, qa/__pycache__) — `rm` needs
`allow_cowork_file_delete` first ("Operation not permitted" on the mount otherwise).
Minor: README em-dashes reworded to English style. **Remaining = Gonzalo's: git
init/push, qa/ publish decision, optional Tableau EN.**

DESIGN REVISIONS (2026-06-18, after Gonzalo's review of the rendered deck): risk
matrix (slide 10) → orange sequential scale; special-requests (slide 9) → horizontal
bars; all 6 charts made minimalist (no axis titles, no numeric scale) to match the
Spanish deck. The Spanish deck already used this style, so it was LEFT UNTOUCHED.
Slide-15 GitHub link → teal `0E7C7B` + real hyperlink (rId4), matching Tableau.
Charts regenerated via `qa/build_charts.py` (rewritten); deck re-embedded by zip-swap
(media names image-5-1..image-10-1, same aspect). Deck written by `cat > file`
(truncate) since the mount blocks unlink. EN repo URL confirmed by Gonzalo:
github.com/GonzaloData/city-hotel-cancellation-analysis-en.

### Original step list (all completed)
1. [Task 12] LAYER-3 INDEPENDENT QA (fresh-eyes subagent): re-audit finished EN repo
   from scratch — figures vs qa/number_registry.md, cross-file coherence, idiomatic
   recruiter-grade English, residual Spanish; AND visually inspect ALL 15 slides
   (presentation/slide-01..15.jpg already rendered). Collect findings P0/P1/P2.
2. [Task 14] Write qa/translation_qa_report.md consolidating the 3 layers + harness +
   known items (below). Mirror the style of docs/portfolio_audit.md.
3. CLEANUP before delivery — DELETE render artifacts (must NOT ship):
   `rm -f presentation/slide-*.jpg presentation/City_Hotel_cancellations.pdf`
   Also remove any qa/__pycache__.
4. present_files to Gonzalo: README.md, the .pptx, qa/translation_qa_report.md,
   notebooks/03_analyze.ipynb. Brief summary.

## Items to surface to Gonzalo (open questions, not errors)
- Slide 15 GitHub URL set to `.../city-hotel-cancellation-analysis-en` (was -es).
  Confirm the real repo URL when he creates the EN GitHub repo.
- Live Tableau dashboard is still Spanish/external — optional EN rebuild (tableau_plan.md is the spec).
- The -en folder has no git history (fresh). Gonzalo inits/pushes.

## GOTCHAS for next session (important)
- The Write tool TRUNCATED build_number_registry.py twice on the host->mount sync.
  For code files in this repo, prefer `cat > file << 'EOF'` via bash, then verify
  with `wc -l` / `python3 -c "import ast; ast.parse(open(f).read())"`. Reads can be stale.
- bash mount path is session-specific (/sessions/<id>/mnt/Proyectos/...); the
  Windows path C:\Users\Lenovo\Desktop\Proyectos\... is stable.
- Re-run notebook 03: needs jinja2>=3.1.2 in kernel python
  (`python3 -m pip install --break-system-packages -U "jinja2>=3.1.2"`), then nbclient
  with resources={"metadata":{"path":"notebooks"}}.
- Regenerate any time: qa/build_number_registry.py, qa/build_charts.py; verify: qa/verify_translation.py.
