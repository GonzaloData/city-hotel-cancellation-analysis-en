# data/raw — Raw data (not included in the repo)

The raw data is not version-controlled (see `.gitignore`). The **already-cleaned
dataset** is at `../clean/hotel_bookings_clean.csv`, so you can reproduce the
analysis (`notebooks/03_analyze.ipynb`) **without downloading anything**.

You only need the original CSV if you want to regenerate the cleaning from scratch
(`notebooks/01_prepare.ipynb` → `02_process.ipynb`).

## How to get the data
1. **Source:** Hotel Booking Demand — https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
2. **License:** CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
3. Download `hotel_bookings.csv` and place it in this folder (`data/raw/hotel_bookings.csv`).

## Dataset citation
> Antonio, N., de Almeida, A., & Nunes, L. (2019). *Hotel booking demand datasets*.
> Data in Brief, 22, 41–49. https://doi.org/10.1016/j.dib.2018.11.126

## Changes from the original (CC BY 4.0)

The derived CSV `../clean/hotel_bookings_clean.csv` is a **modified version** of the original (cleaning: duplicates, outliers, nulls, types, and removal of `company`; 119,390 → 86,999 rows). Detail in [`../../docs/changelog.md`](../../docs/changelog.md). CC BY 4.0 requires stating the changes, hence this note.

The **City Hotel** is an urban hotel in **Lisbon** (the dataset's Resort Hotel is in the
**Algarve**). This location comes from the source article, not from the CSV: the `country`
column is the guest's nationality, not the hotel's location.
