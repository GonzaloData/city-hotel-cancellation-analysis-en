#!/usr/bin/env python3
"""
Regenerate the six presentation charts in English, straight from the clean CSV.

Values are computed from data/clean/hotel_bookings_clean.csv (City Hotel only),
so every label matches qa/number_registry.md exactly. Style mirrors the Spanish
deck (minimalist, "one number per idea"): NO axis titles, NO numeric scale, just
the category labels and the data label on each bar. Palette: teal accent
(#0E7C7B) for what matters, gray for the rest; the risk matrix uses an ORANGE
sequential scale (orange = risk, consistent with the deck's orange callouts).

All six charts share the slide's picture-box aspect (~1.83:1) so they fill the
box natively without distortion. We do NOT use bbox="tight".

Usage (from repo root):  python qa/build_charts.py
Outputs -> presentation/charts/*.png
"""
import os
import numpy as np
import duckdb
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(REPO, "data", "clean", "hotel_bookings_clean.csv")
OUT = os.path.join(REPO, "presentation", "charts")
os.makedirs(OUT, exist_ok=True)

TEAL, GRAY, ORANGE, INK = "#0E7C7B", "#9AA7B5", "#E2711D", "#3C4043"
BASE = "#D0D3D7"  # faint baseline
FIG = (9.6, 5.25)  # ~1.83:1, matches the slide picture box
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 17, "text.color": INK,
    "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "figure.dpi": 170, "savefig.facecolor": "white",
})

con = duckdb.connect()
con.execute(f"CREATE VIEW bookings AS SELECT * FROM '{CSV}'")
con.execute("CREATE VIEW city AS SELECT * FROM bookings WHERE hotel='City Hotel'")
q = lambda s: con.execute(s).fetchall()


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name))
    plt.close(fig)


def strip(ax, keep):
    """Remove every spine/tick except one faint baseline ('left' or 'bottom')."""
    for sp in ("top", "right", "left", "bottom"):
        ax.spines[sp].set_visible(False)
    if keep:
        ax.spines[keep].set_visible(True)
        ax.spines[keep].set_color(BASE)
    ax.tick_params(length=0)


def hbar(name, rows, accent_when, fmt):
    labels = [r[0] for r in rows]
    vals = [r[1] for r in rows]
    colors = [TEAL if accent_when(r) else GRAY for r in rows]
    fig, ax = plt.subplots(figsize=FIG)
    bars = ax.barh(labels, vals, color=colors, height=0.62)
    pad = max(vals) * 0.02
    for b, r in zip(bars, rows):
        ax.text(r[1] + pad, b.get_y() + b.get_height()/2, fmt(r),
                va="center", fontsize=17)
    ax.set_xlim(0, max(vals) * 1.20)
    ax.set_xticks([])
    strip(ax, "left")
    save(fig, name)


# 1 - segment.png  (horizontal; Online TA teal, rest gray)
rows = q("SELECT market_segment, ROUND(AVG(is_canceled)*100,2) FROM city "
         "WHERE market_segment IS NOT NULL GROUP BY 1 ORDER BY 2 ASC")
hbar("segment.png", rows, lambda r: r[0] == "Online TA", lambda r: f"{r[1]:.2f}%")

# 2 - lead_time.png  (vertical; bands >90 teal, <=90 gray)
rows = q("""SELECT CASE WHEN lead_time<=7 THEN '0-7' WHEN lead_time<=30 THEN '8-30'
            WHEN lead_time<=90 THEN '31-90' WHEN lead_time<=180 THEN '91-180' ELSE '180+' END b,
            ROUND(AVG(is_canceled)*100,2) FROM city GROUP BY b ORDER BY MIN(lead_time)""")
labels = [r[0] for r in rows]; vals = [r[1] for r in rows]
colors = [TEAL if l in ("91-180", "180+") else GRAY for l in labels]
fig, ax = plt.subplots(figsize=FIG)
bars = ax.bar(labels, vals, color=colors, width=0.64)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width()/2, v + max(vals)*0.02, f"{v:.2f}%",
            ha="center", fontsize=17)
ax.set_ylim(0, max(vals) * 1.16)
ax.set_yticks([])
strip(ax, "bottom")
save(fig, "lead_time.png")

# 3 - deposit.png  (horizontal; Non Refund teal accent; shows n)
rows = q("SELECT deposit_type, ROUND(AVG(is_canceled)*100,2), COUNT(*) FROM city "
         "GROUP BY 1 ORDER BY 2 ASC")
hbar("deposit.png", rows, lambda r: r[0] == "Non Refund",
     lambda r: f"{r[1]:.2f}%   n={r[2]:,}")

# 4 - lead_time_by_deposit.png  (median lead time; Non Refund teal accent)
rows = q("SELECT deposit_type, ROUND(MEDIAN(lead_time),1) FROM city GROUP BY 1 ORDER BY 2 ASC")
hbar("lead_time_by_deposit.png", rows, lambda r: r[0] == "Non Refund",
     lambda r: f"{r[1]:.1f} d")

# 5 - special_requests.png  (horizontal; 0 on top, teal accent)
rows = q("SELECT CASE WHEN total_of_special_requests=0 THEN '0 requests' ELSE '1+ requests' END p, "
         "ROUND(AVG(is_canceled)*100,2) FROM city GROUP BY p ORDER BY p DESC")  # DESC -> 0 ends on top
hbar("special_requests.png", rows, lambda r: r[0].startswith("0"), lambda r: f"{r[1]:.2f}%")

# 6 - risk_matrix.png  (2x2 heatmap; ORANGE sequential scale, no border)
def rate(seg_clause, lead_clause):
    return q(f"SELECT ROUND(AVG(is_canceled)*100,2) FROM city WHERE market_segment IS NOT NULL "
             f"AND {seg_clause} AND {lead_clause}")[0][0]
rows_lbl = ["Online TA", "Rest"]; cols_lbl = ["lead 0-90", "lead >90"]
seg = {"Online TA": "market_segment='Online TA'", "Rest": "market_segment<>'Online TA'"}
lead = {"lead 0-90": "lead_time<=90", "lead >90": "lead_time>90"}
M = np.array([[rate(seg[r], lead[c]) for c in cols_lbl] for r in rows_lbl])
fig, ax = plt.subplots(figsize=FIG)
ax.imshow(M, cmap="Oranges", vmin=10, vmax=46, aspect="auto")
ax.set_xticks(range(2)); ax.set_xticklabels(cols_lbl, fontsize=17)
ax.set_yticks(range(2)); ax.set_yticklabels(rows_lbl, fontsize=17)
for i in range(2):
    for j in range(2):
        txtcol = "white" if M[i, j] > 38 else INK
        ax.text(j, i, f"{M[i, j]:.2f}%", ha="center", va="center",
                color=txtcol, fontsize=26, fontweight="bold")
for sp in ax.spines.values():
    sp.set_visible(False)
ax.tick_params(length=0)
save(fig, "risk_matrix.png")

print("Charts written to", OUT)
