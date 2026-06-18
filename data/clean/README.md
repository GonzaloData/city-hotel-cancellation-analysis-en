# data/clean — Derived dataset (CC BY 4.0)

`hotel_bookings_clean.csv` is a **modified (cleaned) version** of the
*Hotel Booking Demand* dataset. It is **not** covered by the repository's MIT
license: it is governed by **CC BY 4.0**.

## Attribution (CC BY 4.0)

- **Source:** Hotel Booking Demand — https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand (author: Jesse Mostipak).
- **Original data:** Antonio, N., de Almeida, A., & Nunes, L. (2019). *Hotel booking demand datasets*. Data in Brief, 22, 41–49. https://doi.org/10.1016/j.dib.2018.11.126
- **License:** CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Changes made:** cleaned version (removal of duplicates and isolated outliers, null handling, type conversion, and removal of the `company` column). 119,390 → 86,999 rows. Full detail in [`../../docs/changelog.md`](../../docs/changelog.md).

## Contents

- Retains the **two hotels** from the original dataset (City Hotel + Resort Hotel). The project analysis filters to **City Hotel** (53,050 bookings) in `sql/04_analyze.sql`.
- **31 columns** (the original `company` was removed during cleaning).

## Privacy

The file contains **no personally identifiable data**: there are no names or
individual identifiers. `country` is the guest's (aggregated) nationality, and
`agent`/`company` are organization IDs, not individuals.
