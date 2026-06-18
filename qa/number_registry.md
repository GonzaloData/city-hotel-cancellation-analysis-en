# Number registry — canonical figures (source of truth)

> Every figure cited anywhere in the English repo (README, docs, notebooks, SQL,
> slides, charts) **must match this table**, which is recomputed straight from
> `data/clean/hotel_bookings_clean.csv` (City Hotel only) by
> [`build_number_registry.py`](build_number_registry.py). No number is taken from
> the prose; each is re-derived from the data and tied to its query.
>
> **Verified 2026-06-18 with DuckDB — 0 discrepancies vs. the source data.**
> Canonical values shown in **English number format** (period decimal, comma
> thousands). The prose rounds some of these for headlines (rounding column).

## Base (Q0 · Q1)

| Figure | Canonical value | Headline rounding |
|---|---|---|
| City Hotel bookings | 53,050 | — |
| Cancellations (City) | 15,953 | — |
| Cancellation rate | 30.07% | "3 in 10" |
| Clean dataset (both hotels) | 86,999 | — |
| Raw dataset | 119,390 | — |

## Sales channel / market segment (Q4 · Q6 · Q7)

| Segment | Cancel rate | Canceled | n |
|---|---|---|---|
| Online TA | 36.10% | 12,543 | 34,743 |
| Groups | 33.87% | 887 | 2,619 |
| Aviation | 19.91% | 45 | 226 |
| Offline TA/TO | 17.35% | 1,255 | 7,235 |
| Direct | 16.43% | 905 | 5,509 |
| Corporate | 11.86% | 263 | 2,217 |
| Complementary | 10.62% | 53 | 499 |

- **Online TA vs. the rest:** 36.10% vs. **18.62%** (≈1.9×).
- **Online TA = 78.62% of all cancellations** (headline: **79%**) with **65.49%** of volume (headline: **65%**). Share of all city cancellations per SQL Q6 (denominator = all 15,953 cancellations).

## Lead time (Q3)

| Band (days) | Cancel rate | Canceled | n |
|---|---|---|---|
| 0–7 | 10.51% | 1,028 | 9,782 |
| 8–30 | 27.86% | 2,922 | 10,488 |
| 31–90 | 33.17% | 5,008 | 15,100 |
| 91–180 | 36.72% | 4,223 | 11,502 |
| 180+ | 44.87% | 2,772 | 6,178 |

Headline: monotonic rise **from 11% to 45%**; cut-off threshold = **90+ days**.

## Deposit type (Q8 · Q9)

| Deposit | Cancel rate | n | Lead-time median | Lead-time mean |
|---|---|---|---|---|
| Non Refund | 97.16% | 844 | 198.5 | 223.7 |
| Refundable | 66.67% | 15 | 52.0 | 82.5 |
| No Deposit | 28.98% | 52,191 | 49.0 | 75.2 |

Headline contrast: **97% vs. 29%**. Non Refund are **91% Groups + Offline TA/TO** (selection, not causation; supported by Q8b).

## Special requests (Q12)

| Requests | Cancel rate | n | % of volume | % of cancellations |
|---|---|---|---|---|
| 0 | 38.36% | 26,197 | 49.38% (≈49%) | 62.99% (≈63%) |
| 1+ | 21.99% | 26,853 | 50.62% | 37.01% |

Headline: **38% vs. 22%** (1.74×).

## Highest-risk cross (Q15)

| Group | Cancel rate | Canceled | n |
|---|---|---|---|
| Online TA · lead >90 | 44.70% | 5,419 | 12,122 |
| Online TA · lead 0–90 | 31.49% | 7,124 | 22,621 |
| Rest · lead >90 | 28.36% | 1,576 | 5,558 |
| Rest · lead 0–90 | 14.37% | 1,832 | 12,747 |

- Headline: **45%** (44.70%) = **3.1×** the safest group (14.37%).
- Risk profile (Online TA · lead >90): **12,122 bookings = 22.9% of volume (≈23%)**, **5,419 = 34.0% of all cancellations**.

## Customer signals (Q13 · Q13b · Q14)

| Signal | Cancel rate | n |
|---|---|---|
| Repeat guest (=1) | 11.35% | 1,656 |
| Not repeat (=0) | 30.67% | 51,394 |
| Previous cancellations = 0 | 29.20% | 51,878 |
| Previous cancellations = 1 | 80.35% | 962 |
| Previous cancellations = 2+ | 15.24% | 210 |
| Prev = 1 **with No Deposit** | 75.68% | 777 |

## ADR quartiles (Q10) — NTILE; reproducible within ±0.1pp

| Quartile | ADR range | Cancel rate | n |
|---|---|---|---|
| Q1 | 0.00–84.33 | 23.33% | 13,263 |
| Q2 | 84.33–105.40 | 29.03% | 13,263 |
| Q3 | 105.40–134.10 | 33.17% | 13,262 |
| Q4 | 134.10–510.00 | 34.76% | 13,262 |

Headline: weak signal, **23.33% → 34.76%**.

## Descriptives (Q1)

| Variable | Mean | Median | Min | Max | Std |
|---|---|---|---|---|---|
| lead_time | 77.61 | 50.0 | 0 | 629 | 82.01 |
| adr | 111.30 | 105.40 | 0.00 | 510.00 | 41.93 |
| total_of_special_requests | 0.71 | 1.0 | 0 | 5 | 0.83 |

## Seasonality — April (Q2)

April is the only month above baseline in every year with data: **2016 = 31.1%**, **2017 = 37.5%**.
