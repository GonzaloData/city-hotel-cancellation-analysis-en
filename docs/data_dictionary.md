# Data dictionary

Profile of the dataset used in the analysis: source, license, column dictionary, and known limitations.

> **Scope of this dictionary.** It describes the **schema of the original dataset** (32 columns). The CSV in `data/clean/` is a **modified (cleaned) version**: the `company` column was removed and the `"Undefined"`/NaN values were handled, among other changes. The counts of nulls, "Undefined," and outliers below reflect the **original** state (Phase 2 profiling); the details of the treatment are in [`changelog.md`](changelog.md).

## Source

| Field | Detail |
|---|---|
| Name | Hotel Booking Demand |
| Origin | Kaggle (author: Jesse Mostipak). Original data: Antonio, de Almeida & Nunes (2019), *Data in Brief* |
| URL | https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand |
| License | CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/ |
| Period (arrival date) | Jul 2015 – Aug 2017 |
| Range of `reservation_status_date` | Oct 2014 – Sep 2017 |
| Original size | 119,390 rows × 32 columns |
| Size after cleaning | 86,999 rows (see `changelog.md`) |
| Target variable | `is_canceled` |

The **City Hotel** is an urban hotel in **Lisbon** and the **Resort Hotel** is a vacation hotel in the **Algarve** (Portugal). This location comes from the source paper, not the CSV (the `country` column is the guest's nationality, not the hotel's location). This analysis focuses solely on the City Hotel.

> Citation: Antonio, N., de Almeida, A., & Nunes, L. (2019). *Hotel booking demand datasets*. Data in Brief, 22, 41–49. https://doi.org/10.1016/j.dib.2018.11.126

## Column dictionary

The categorical values are the dataset's actual values (obtained with `value_counts()`), untranslated.

| Column | Type | Description | Values / range |
|---|---|---|---|
| `hotel` | str | Hotel type | City Hotel, Resort Hotel |
| `is_canceled` | int | Whether the booking was canceled | 0 (No), 1 (Yes) |
| `lead_time` | int | Days between booking and arrival | integer ≥ 0 |
| `arrival_date_year` | int | Arrival year | 2015, 2016, 2017 |
| `arrival_date_month` | str | Arrival month | January … December |
| `arrival_date_week_number` | int | Arrival week of the year | 1–53 |
| `arrival_date_day_of_month` | int | Arrival day of the month | 1–31 |
| `stays_in_weekend_nights` | int | Weekend nights | integer ≥ 0 |
| `stays_in_week_nights` | int | Weeknights | integer ≥ 0 |
| `adults` | int | No. of adults | integer ≥ 0 |
| `children` | float | No. of children | integer ≥ 0 (has NaN) |
| `babies` | int | No. of babies | integer ≥ 0 |
| `meal` | str | Meal plan | BB (bed & breakfast), HB (half board), FB (full board), SC (self catering), Undefined |
| `country` | str | Customer's country of origin | ISO 3166-1 alpha-3 code; 178 countries; 488 NaN |
| `market_segment` | str | Market segment | Direct, Corporate, Online TA, Offline TA/TO, Groups, Complementary, Aviation, Undefined |
| `distribution_channel` | str | Distribution channel | Direct, Corporate, TA/TO, GDS, Undefined |
| `is_repeated_guest` | int | Repeat guest | 0 (No), 1 (Yes) |
| `previous_cancellations` | int | Customer's previous cancellations | integer ≥ 0 |
| `previous_bookings_not_canceled` | int | Previous bookings not canceled | integer ≥ 0 |
| `reserved_room_type` | str | Reserved room type | A–H, L, P (encoded) |
| `assigned_room_type` | str | Assigned room type | A–I, K, L, P (encoded) |
| `booking_changes` | int | No. of changes to the booking | integer ≥ 0 |
| `deposit_type` | str | Deposit type | No Deposit, Non Refund, Refundable |
| `agent` | float | Agency ID | numeric ID (has NaN) |
| `company` | float | Company ID (only in the **original** dataset) | **Removed in cleaning** (94% NaN); not in `data/clean/` |
| `days_in_waiting_list` | int | Days on the waiting list | integer ≥ 0 |
| `customer_type` | str | Customer type | Transient, Transient-Party, Contract, Group |
| `adr` | float | Average Daily Rate | decimal (has a negative minimum) |
| `required_car_parking_spaces` | int | Parking spaces requested | integer ≥ 0 |
| `total_of_special_requests` | int | No. of special requests | integer ≥ 0 |
| `reservation_status` | str | Final booking status | Check-Out, Canceled, No-Show |
| `reservation_status_date` | str | Date of the last status | YYYY-MM-DD (it is text; converted to a date in Phase 3) |

## Missing values and limitations

> The counts in this section reflect the **original dataset** (Phase 2 profiling). The clean CSV no longer contains these issues; see the treatment in [`changelog.md`](changelog.md).

### Real nulls (NaN)
`company` 112,593 (94.3%) · `agent` 16,340 (13.7%) · `country` 488 (0.4%) · `children` 4 (~0%).

### Disguised nulls (text "Undefined," not NaN)
`meal` 1,169 · `distribution_channel` 5 · `market_segment` 2. pandas does not count them as nulls, so there is more missing data than `isnull()` reports.

### Outliers / suspicious values
`adr` min **−6.38** (impossible) and max **5,400** (extreme) · `adults` max 55 · `children` max 10 · `babies` max 10 · `stays_in_week_nights` max 50.

### Other considerations
- **Exact duplicates:** 31,994 rows. Without a unique booking ID, there's no way to tell an error-duplicate from two legitimate identical bookings.
- **180 rows with 0 guests** (`adults + children + babies = 0`).
- **Geography:** two hotels in Portugal (City = Lisbon, Resort = Algarve; location from the paper, not the CSV) → does not generalize to other markets.
- **Recency:** 2015–2017, pre-COVID → does not reflect current demand.
- **Data leakage:** `reservation_status` and `reservation_status_date` reveal the outcome (Canceled/No-Show = cancellation) and are only known AFTER the booking → they are not used as predictors in the analysis.

### ROCCC assessment
- **Reliable:** yes (consistent; a few outliers and nulls handled during cleaning).
- **Original:** partial (Kaggle secondary source; original = Antonio et al., 2019 paper).
- **Comprehensive:** yes (32 variables; covers all the guiding questions).
- **Current:** no (2015–2017 data, pre-COVID).
- **Cited:** yes (citable authors and publication).
