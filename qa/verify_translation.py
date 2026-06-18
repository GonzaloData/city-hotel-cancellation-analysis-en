#!/usr/bin/env python3
"""
Translation supervision harness — run any time to re-check the English repo.

Four automated gates (the supervision system the project ships with):

  1. NUMBERS   recompute every canonical figure from the CSV and diff it against
               qa/number_registry.json (catches any data drift or stale figure).
  2. SQL       execute sql/04_analyze.sql on DuckDB and confirm the baseline
               (53,050 bookings / 30.07%) reproduces.
  3. SPANISH   scan every shipped text file for residual Spanish (accents +
               stopwords), excluding the bilingual glossary and an allowlist
               (author name, live Tableau URL, GitHub handle).
  4. LINKS     resolve every relative Markdown link and confirm the target exists.

Exit code 0 = all gates pass. Usage (from repo root):  python qa/verify_translation.py
"""
import os, re, json, sys, glob

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "qa"))
fails = []


def gate(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


# 1. NUMBERS ----------------------------------------------------------------
try:
    import build_number_registry as bnr
    fresh = bnr.build()
    saved = json.load(open(os.path.join(REPO, "qa", "number_registry.json"), encoding="utf-8"))
    gate("numbers reproduce from CSV == registry", fresh == saved,
         "registry matches a fresh recompute" if fresh == saved else "registry differs from recompute")
except Exception as e:
    gate("numbers reproduce", False, f"error: {e}")

# 2. SQL --------------------------------------------------------------------
try:
    import duckdb
    raw = open(os.path.join(REPO, "sql", "04_analyze.sql"), encoding="utf-8").read()
    code = "\n".join(l for l in raw.splitlines() if not l.lstrip().startswith("--"))
    con = duckdb.connect()
    os.chdir(os.path.join(REPO, "sql"))
    n_ok = 0
    for stmt in [s.strip() for s in code.split(";") if s.strip()]:
        con.execute(stmt); n_ok += 1
    base = con.execute("SELECT COUNT(*), ROUND(AVG(is_canceled)*100,2) FROM city").fetchone()
    os.chdir(REPO)
    gate("SQL executes & baseline reproduces", base == (53050, 30.07), f"{n_ok} statements, base={base}")
except Exception as e:
    os.chdir(REPO)
    gate("SQL executes", False, f"error: {e}")

# 3. SPANISH ----------------------------------------------------------------
ALLOW = ["Almeida", "gonzalo.gil.pereira", "CityHotelFactoresdecancelacin",
         "Factoresdecancelacin", "GonzaloData", "Antonio"]
STOP = r"\b(reservas|cancelaci[oó]n|antelaci[oó]n|dep[oó]sito|hu[eé]sped|ni[ñn]os|peticiones|" \
       r"hallazgo|limpieza|esta|para|por|con|los|las|una|según|también|análisis|columna)\b"
ACC = r"[áéíóúñ¿¡«»]"
scan = (glob.glob(os.path.join(REPO, "*.md")) + glob.glob(os.path.join(REPO, "docs", "*.md")) +
        glob.glob(os.path.join(REPO, "data", "**", "*.md"), recursive=True) +
        glob.glob(os.path.join(REPO, "presentation", "*.md")) +
        glob.glob(os.path.join(REPO, "sql", "*.sql")) +
        glob.glob(os.path.join(REPO, "notebooks", "*.ipynb")) +
        [os.path.join(REPO, "LICENSE"), os.path.join(REPO, "requirements.txt"), os.path.join(REPO, ".gitignore")])
sp_hits = []
for f in scan:
    if not os.path.isfile(f):
        continue
    if f.endswith(".ipynb"):
        d = json.load(open(f, encoding="utf-8"))
        text = "\n".join("".join(c.get("source", [])) for c in d["cells"])
    else:
        text = open(f, encoding="utf-8", errors="replace").read()
    for ln in text.splitlines():
        if any(a in ln for a in ALLOW):
            continue
        if re.search(ACC, ln) or re.search(STOP, ln, re.I):
            sp_hits.append(f"{os.path.relpath(f, REPO)}: {ln.strip()[:80]}")
gate("no residual Spanish in shipped files", not sp_hits,
     "clean" if not sp_hits else f"{len(sp_hits)} line(s): " + " || ".join(sp_hits[:5]))

# 4. LINKS ------------------------------------------------------------------
link_hits = []
for f in glob.glob(os.path.join(REPO, "**", "*.md"), recursive=True):
    base = os.path.dirname(f)
    for m in re.finditer(r"\]\(([^)#]+)\)", open(f, encoding="utf-8").read()):
        tgt = m.group(1).strip()
        if tgt.startswith("http") or tgt.startswith("mailto"):
            continue
        if not os.path.exists(os.path.normpath(os.path.join(base, tgt))):
            link_hits.append(f"{os.path.relpath(f, REPO)} -> {tgt}")
gate("internal Markdown links resolve", not link_hits,
     "all resolve" if not link_hits else f"{len(link_hits)} broken: " + " || ".join(link_hits[:5]))

print("\n" + ("ALL GATES PASSED ✅" if not fails else f"FAILURES: {fails}"))
sys.exit(1 if fails else 0)
