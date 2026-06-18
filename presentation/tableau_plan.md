# Tableau dashboard — visualization specification

Specification of the views in the dashboard published on Tableau Public (linked in the README). The dashboard reproduces, in visual form, the findings of the SQL analysis (`sql/04_analyze.sql`), with the data filtered to the City Hotel (53,050 bookings).

## Visual convention

Each sheet's title is the insight, not a neutral name. Teal accent color (`#0E7C7B`) for what's relevant, gray for the rest and orange (`#E2711D`) only for the highest risk. Consistent percentage scale across comparable charts.

## Calculated fields

- **Cancellation rate** = `AVG([Is Canceled])`, percentage format.
- **Lead time band** = bands 0-7, 8-30, 31-90, 91-180, 180+.
- **Segment group** = Online TA / Rest.
- **Lead group** = lead >90 / lead 0-90.

## Visualizations

| Sheet | Slide | Type | Fields | What it shows |
|---|---|---|---|---|
| Segment | 5 | horizontal bars | `market_segment` × rate | Online TA is the channel that cancels the most (36.10%) |
| Lead time | 6 | vertical bars | lead time band × rate | cancellation grows with lead time (11% → 45%) |
| Deposit | 7 | bars | `deposit_type` × rate | Non Refund cancels 97.16% |
| Lead time by deposit | 8 | bars | `deposit_type` × `MEDIAN(lead_time)` | Non Refund are ~6-month bookings (median 198.5 d) |
| Special requests 0 vs 1+ | 9 | bars | number of requests × rate | with no requests, cancellation nearly doubles (38% vs. 22%) |
| Risk matrix 2×2 | 10 | heatmap | segment group × lead group, color = rate | the highest-risk profile: Online TA + lead >90 = 44.70% |

## Reproducibility notes

- When importing the CSV, Tableau renames the fields: `is_canceled` → `Is Canceled`, `lead_time` → `Lead Time`, `market_segment` → `Market Segment`, `deposit_type` → `Deposit Type`.
- `market_segment` has 2 nulls: they are filtered out (`≠ Null`) to replicate the `WHERE … IS NOT NULL` from the SQL. With that filter, the risk matrix gives exactly 44.70% / 14.37%.
- `Lead time band` is sorted manually (0-7 → 8-30 → 31-90 → 91-180 → 180+), not alphabetically.
- `is_canceled` is 0/1, so `AVG` returns the cancellation rate directly.
