# Data changelog

> A record of EVERY Phase 3 transformation (cleaning), in execution order. Mirror of `3️⃣ Fase 3 Process.md`.
> Dataset: **119,390 → 86,999 rows (−32,391)**. Code: `notebooks/02_process.ipynb`.

| #  | Date       | Transformation | Reason | Tool |
| -- | ---------- | -------------- | ------ | ----------- |
| 1  | 2026-06-09 | Remove exact duplicates (119,390 → 87,396) | No unique ID; rows 100% identical across all 32 columns = likely export duplicates. | Python, pandas |
| 2  | 2026-06-09 | `"Undefined"` → NaN in `meal`, `distribution_channel`, `market_segment` | Nulls disguised as a category; unify missing values before handling them. | Python, pandas |
| 3  | 2026-06-09 | Remove `company` column | 94% missing values → unusable. | Python, pandas |
| 4  | 2026-06-09 | `agent`: NaN → `0` | Numeric ID; `0` = no agency (direct sale). Do not impute with the mean. | Python, pandas |
| 5  | 2026-06-09 | `country`: NaN → `"Unknown"` | Categorical; "Unknown" is honest and clear for stakeholders. | Python, pandas |
| 6  | 2026-06-09 | `children`: NaN → `0` (4 rows) | Reasonable to assume 0 children when the value is missing. | Python, pandas |
| 7  | 2026-06-09 | Remove row with negative `adr` (−6.38) | Negative rate = impossible error. `adr = 0` is kept (complimentary). | Python, pandas |
| 8  | 2026-06-10 | Remove isolated outliers: `adr ≥ 5400`, `babies ≥ 9`, `children ≥ 10` | Isolated, with a sharp jump from the rest (next: adr 510, babies 2, children 3) → likely errors. | Python, pandas |
| 9  | 2026-06-10 | Remove bookings with no occupants (`adults + children + babies = 0`) | Invalid record for demand analysis (≈180 detected in Phase 2). | Python, pandas |
| 10 | 2026-06-10 | Remove bookings with `adults = 0` and `children`/`babies > 0` (219 rows) | A minor cannot be the only guest without a responsible adult = invalid record. | Python, pandas |
| 11 | 2026-06-10 | `reservation_status_date`: text → datetime | Fix the type. `reservation_status`(_date) excluded as predictors in Phase 4 (data leakage). | Python, pandas |
| 12 | 2026-06-10 | Final re-dedup (7 rows): 87,006 → **86,999** | After removing `company` and imputing, 7 rows ended up identical. | Python, pandas |
| 13 | 2026-06-10 | **Keep** `adults` (26–55) and `stays_in_week_nights` (30–50) | Smooth gradient → groups / long stays, not errors. Conscious decision. | Decision |
| 14 | 2026-06-10 | **Keep** NaN in `meal` (492), `market_segment` (2), `distribution_channel` (5) | Real missing values (former "Undefined"); excluded when grouping in Phase 4 (`dropna`). | Decision |
