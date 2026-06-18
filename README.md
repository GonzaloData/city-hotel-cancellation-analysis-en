# City Hotel — Booking cancellation drivers analysis

**Who cancels a hotel booking, and why?** Analysis of **53,050 bookings** from an urban hotel in Lisbon (Jul 2015 – Aug 2017), where **3 in 10 bookings are canceled (30.07%)**. Capstone project for the **Google Data Analytics** certificate.

> **SQL (DuckDB) · Python (pandas) · Jupyter · Tableau** — a reproducible analysis, documented end to end.

📊 **Interactive dashboard:** [City Hotel — Cancellation drivers (Tableau Public)](https://public.tableau.com/app/profile/gonzalo.gil.pereira2437/viz/CityHotelFactoresdecancelacindereservas/Factoresdecancelacin)

---

## The problem

Identify the factors that most influence booking cancellations at the City Hotel and turn them into recommendations to **reduce the cancellation rate and improve occupancy forecasting**. Every cancellation is a room resold late or left empty: it hits revenue, overbooking, and staff planning.

**Guiding questions:** cancellation rate by month · lead time · segment/channel · deposit type · price (ADR) and special requests · customer signals (repeat guest, previous cancellations).

## The data

- **Source:** [Hotel Booking Demand](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand) (Kaggle) — **CC BY 4.0** license. Original data: Antonio, de Almeida & Nunes (2019), *Data in Brief*.
- **Period and size:** Jul 2015 – Aug 2017 · 119,390 bookings → **86,999 after cleaning** · 53,050 for the City Hotel.
- The **City Hotel** is an urban hotel in **Lisbon** (location from the source paper, not the CSV).
- Column dictionary and limitations in [`docs/data_dictionary.md`](docs/data_dictionary.md). The clean CSV (in `data/clean/`) is a **modified version** of the original — cleaning documented in [`docs/changelog.md`](docs/changelog.md) and attribution in [`data/clean/README.md`](data/clean/README.md) — while the raw data is not version-controlled (see [`data/raw/README.md`](data/raw/README.md)).

## Method (Ask → Act)

1. **Prepare** — dataset profiling ([`notebooks/01_prepare.ipynb`](notebooks/01_prepare.ipynb)).
2. **Process** — documented cleaning, 119,390 → 86,999 rows ([`notebooks/02_process.ipynb`](notebooks/02_process.ipynb) · [`docs/changelog.md`](docs/changelog.md)).
3. **Analyze** — analysis in **SQL on DuckDB** ([`notebooks/03_analyze.ipynb`](notebooks/03_analyze.ipynb) · queries in [`sql/04_analyze.sql`](sql/04_analyze.sql)).
4. **Share / Act** — presentation, dashboard, and recommendations ([`presentation/`](presentation/)).

A **descriptive + correlational** analysis: it measures association, not causation. `reservation_status` and `reservation_status_date` are excluded due to *data leakage*.

## Key findings

Baseline: **City Hotel, 53,050 bookings, 30.07% cancellation rate**.

1. **Cancellation is, above all, a channel phenomenon.** Online TA cancels **36.10%** and concentrates **79% of all the hotel's cancellations** (with 65% of volume): nearly double the rest of the channels combined (18.62%).
2. **The more lead time, the more cancellations.** The rate rises monotonically with lead time: from **10.51%** (0–7 days) to **44.87%** (180+ days), with a clear jump beyond 90 days.
3. **Signals compound, they don't just add up.** Online TA **+** booked more than 90 days ahead = **44.70%** cancellation (3.1× the safest group, 14.37%). That single profile is **23% of volume** and **34% of all cancellations**.
4. **The most extreme figure misleads.** Non Refund rates cancel **97.16%**… but that's **selection, not causation**: these are bookings made ~6 months ahead (median of 198.5 days) and 91% Groups + Offline TA/TO. Association ≠ causation.
5. **Actionable customer signals.** With no special requests the cancellation rate is **38.36%** versus 21.99% (1.74×); and those who have canceled before **re-cancel at 80.35%**, independent of deposit.

## Recommendations

1. **Staggered confirmation** on Online TA bookings made more than 90 days ahead (reminders at 60 and 30 days before the stay): it acts on **12,122 bookings (23% of volume) that drive 34% of cancellations**.
2. **Encourage pre-arrival engagement** (special requests, upgrades, online check-in) and add the "0 requests" profile to risk scoring.
3. **Risk-based guarantee**, not a blanket Non Refund policy: the analysis shows the deposit **does not cause** the cancellation.

## Repository structure

```
.
├── README.md
├── requirements.txt
├── data/
│   ├── raw/README.md            # how to download the original dataset (not version-controlled)
│   └── clean/hotel_bookings_clean.csv
├── notebooks/
│   ├── 01_prepare.ipynb         # profiling
│   ├── 02_process.ipynb         # cleaning
│   └── 03_analyze.ipynb         # analysis (SQL/DuckDB)
├── sql/
│   └── 04_analyze.sql           # 18 queries (Q0–Q15 + sub-analyses Q8b, Q13b)
├── docs/
│   ├── business_task.md
│   ├── data_dictionary.md
│   └── changelog.md
└── presentation/
    ├── City_Hotel_cancellations.pptx
    ├── presentation_script.md
    ├── tableau_plan.md
    └── charts/
```

## How to reproduce

```bash
pip install -r requirements.txt
```

The clean CSV is already in `data/clean/`, so you just need to open and run `notebooks/03_analyze.ipynb` (DuckDB queries the CSV directly). To regenerate the cleaning from scratch, download the original dataset (see `data/raw/README.md`) and run notebooks `01` → `02` → `03`.

## Limitations

A single urban hotel (City Hotel, Lisbon) · 26 months (Jul 2015 – Aug 2017), pre-COVID data · association analysis, not causation · Non Refund not causally assessable (sample selection) · ADR as a price proxy.

## License

The **code and documentation** in this repository are released under the **MIT** license (see [`LICENSE`](LICENSE)). The **dataset** `data/clean/hotel_bookings_clean.csv` is **not** covered by MIT: it is a derivative of *Hotel Booking Demand* and is redistributed under **CC BY 4.0** with attribution and an indication of changes (see [`data/clean/README.md`](data/clean/README.md)).

## Author

**Gonzalo Gil Pereira** · [LinkedIn](https://www.linkedin.com/in/gonzalo-gil-pereira-b8470a179/)
