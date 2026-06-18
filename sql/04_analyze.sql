-- ============================================================================
-- 04_analyze.sql  —  Phase 4 Analyze (Google DA Capstone)
-- Dataset: data/clean/hotel_bookings_clean.csv  ·  Focus: City Hotel (Lisbon)
-- Engine: DuckDB
--
-- Pure-SQL adaptation of the queries from notebook 03_analyze.ipynb
-- (audited twice: pandas vs DuckDB). Run and verified on 2026-06-16:
-- all of them reproduce the figures in the report.
--
-- Run (DuckDB CLI, from the sql/ folder):
--   duckdb < 04_analyze.sql
-- Paths are relative to sql/  ->  ../data/clean/...
--
-- BASELINE: City Hotel, 53,050 bookings, 30.07% cancellation rate
-- ============================================================================


-- ----------------------------------------------------------------------------
-- Q0 · SETUP — working views
--   bookings = the whole CSV  ·  city = City Hotel only
-- ----------------------------------------------------------------------------
CREATE OR REPLACE VIEW bookings AS
    SELECT * FROM '../data/clean/hotel_bookings_clean.csv';

CREATE OR REPLACE VIEW city AS
    SELECT * FROM bookings WHERE hotel = 'City Hotel';

-- Check: total bookings vs total city
SELECT
    (SELECT COUNT(*) FROM bookings) AS total_bookings,
    (SELECT COUNT(*) FROM city)     AS total_city;


-- ----------------------------------------------------------------------------
-- Q1 · DESCRIPTIVES — mean, median, min, max, standard deviation
--   Key variables: lead_time, adr, total_of_special_requests (city view)
-- ----------------------------------------------------------------------------
SELECT 'lead_time' AS variable,
       ROUND(AVG(lead_time), 2)    AS mean,
       ROUND(MEDIAN(lead_time), 2) AS median,
       MIN(lead_time)              AS minimum,
       MAX(lead_time)              AS maximum,
       ROUND(STDDEV(lead_time), 2) AS stddev
FROM city
UNION ALL
SELECT 'adr',
       ROUND(AVG(adr), 2), ROUND(MEDIAN(adr), 2),
       MIN(adr), MAX(adr), ROUND(STDDEV(adr), 2)
FROM city
UNION ALL
SELECT 'special_requests',
       ROUND(AVG(total_of_special_requests), 2),
       ROUND(MEDIAN(total_of_special_requests), 2),
       MIN(total_of_special_requests),
       MAX(total_of_special_requests),
       ROUND(STDDEV(total_of_special_requests), 2)
FROM city;

-- Overall cancellation rate for the city view (= 30.07%)
SELECT ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct
FROM city;


-- ----------------------------------------------------------------------------
-- Q2 · P1 — cancellations by MONTH, broken down by year
--   Finding: weak seasonality; only April stays above baseline in every year
--   (2016 = 31.1% , 2017 = 37.5%). March 2016 = 27.3 , October 2016 = 31.8.
-- ----------------------------------------------------------------------------
SELECT
    arrival_date_month,
    ROUND(AVG(CASE WHEN arrival_date_year = 2015 THEN is_canceled END) * 100, 1) AS pct_2015,
    ROUND(AVG(CASE WHEN arrival_date_year = 2016 THEN is_canceled END) * 100, 1) AS pct_2016,
    ROUND(AVG(CASE WHEN arrival_date_year = 2017 THEN is_canceled END) * 100, 1) AS pct_2017,
    ROUND(AVG(is_canceled) * 100, 1) AS pct_total,
    SUM(is_canceled)                 AS cancellations_total,
    COUNT(*)                         AS bookings_total
FROM city
GROUP BY arrival_date_month
ORDER BY CASE arrival_date_month
    WHEN 'January' THEN 1  WHEN 'February' THEN 2  WHEN 'March' THEN 3
    WHEN 'April' THEN 4    WHEN 'May' THEN 5       WHEN 'June' THEN 6
    WHEN 'July' THEN 7     WHEN 'August' THEN 8    WHEN 'September' THEN 9
    WHEN 'October' THEN 10 WHEN 'November' THEN 11 WHEN 'December' THEN 12
END;


-- ----------------------------------------------------------------------------
-- Q3 · P2 — cancel rate by lead_time BAND
--   Finding: monotonic 10.51% (0-7) -> 44.87% (180+). Cut-off threshold: 90+.
-- ----------------------------------------------------------------------------
SELECT
    CASE
        WHEN lead_time <= 7   THEN '0-7'
        WHEN lead_time <= 30  THEN '8-30'
        WHEN lead_time <= 90  THEN '31-90'
        WHEN lead_time <= 180 THEN '91-180'
        ELSE '180+'
    END AS lead_time_band,
    ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
    SUM(is_canceled)                 AS cancellations,
    COUNT(*)                         AS bookings
FROM city
GROUP BY lead_time_band
ORDER BY MIN(lead_time);


-- ----------------------------------------------------------------------------
-- Q4 · P3a — cancel rate by market_segment
--   Finding: Online TA = 36.10%. (COUNT kept visible: small groups
--   are not comparable with large ones.)
-- ----------------------------------------------------------------------------
SELECT
    market_segment,
    ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
    SUM(is_canceled)                 AS cancellations,
    COUNT(*)                         AS bookings
FROM city
WHERE market_segment IS NOT NULL
GROUP BY market_segment
ORDER BY cancel_rate_pct DESC;


-- ----------------------------------------------------------------------------
-- Q5 · P3b — cancel rate by distribution_channel
-- ----------------------------------------------------------------------------
SELECT
    distribution_channel,
    ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
    SUM(is_canceled)                 AS cancellations,
    COUNT(*)                         AS bookings
FROM city
WHERE distribution_channel IS NOT NULL
GROUP BY distribution_channel
ORDER BY cancel_rate_pct DESC;


-- ----------------------------------------------------------------------------
-- Q6 · P3c — SHARE of each segment in total cancellations
--   Finding: Online TA = 79% of ALL cancellations (65% of volume).
-- ----------------------------------------------------------------------------
SELECT
    market_segment,
    SUM(is_canceled) AS cancellations,
    ROUND(SUM(is_canceled) * 100.0 / (SELECT SUM(is_canceled) FROM city), 2)
        AS pct_of_all_cancellations
FROM city
WHERE market_segment IS NOT NULL
GROUP BY market_segment
ORDER BY cancellations DESC;


-- ----------------------------------------------------------------------------
-- Q7 · P3d — Online TA vs EVERYONE ELSE
--   Finding: 36.10% vs 18.62% = 1.9x.
-- ----------------------------------------------------------------------------
SELECT
    CASE WHEN market_segment = 'Online TA' THEN 'Online TA' ELSE 'Rest' END AS group_label,
    ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
    SUM(is_canceled)                 AS cancellations,
    COUNT(*)                         AS bookings
FROM city
WHERE market_segment IS NOT NULL
GROUP BY group_label;


-- ----------------------------------------------------------------------------
-- Q8 · P4a — cancel rate by deposit_type
--   Finding: Non Refund = 97.16% (n=844, 1.6% of bookings) = SELECTION,
--   not causation (confirmed in Q9 and Q8b).
-- ----------------------------------------------------------------------------
SELECT
    deposit_type,
    ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
    SUM(is_canceled)                 AS cancellations,
    COUNT(*)                         AS bookings
FROM city
GROUP BY deposit_type
ORDER BY cancel_rate_pct DESC;


-- ----------------------------------------------------------------------------
-- Q8b · P4a (cross) — deposit_type x market_segment: who uses each deposit?
--   Supports the selection reading: Non Refund is 91% Groups + Offline TA/TO.
-- ----------------------------------------------------------------------------
SELECT
    deposit_type,
    market_segment,
    ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
    SUM(is_canceled)                 AS cancellations,
    COUNT(*)                         AS bookings
FROM city
WHERE market_segment IS NOT NULL
GROUP BY deposit_type, market_segment
ORDER BY deposit_type, bookings DESC;


-- ----------------------------------------------------------------------------
-- Q9 · P4b — lead time by deposit_type
--   Finding: Non Refund median 198.5 d vs ~49 d for the rest -> it's not the
--   deposit, it's that these are long-lead-time bookings.
-- ----------------------------------------------------------------------------
SELECT
    deposit_type,
    ROUND(AVG(lead_time), 1)    AS lead_time_mean,
    ROUND(MEDIAN(lead_time), 1) AS lead_time_median,
    COUNT(*)                    AS bookings
FROM city
GROUP BY deposit_type
ORDER BY lead_time_mean DESC;


-- ----------------------------------------------------------------------------
-- Q10 · P5a — cancel rate by ADR QUARTILE (NTILE 4)
--   Finding: weak, 23.33% -> 34.76% from quartile 1 to 4.
--   (Note: NTILE ties -> reproducible within +/-0.1pp.)
-- ----------------------------------------------------------------------------
WITH q AS (
    SELECT is_canceled, adr,
           NTILE(4) OVER (ORDER BY adr) AS adr_quartile
    FROM city
)
SELECT
    adr_quartile,
    MIN(adr)                         AS adr_min,
    MAX(adr)                         AS adr_max,
    ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
    SUM(is_canceled)                 AS cancellations,
    COUNT(*)                         AS bookings
FROM q
GROUP BY adr_quartile
ORDER BY adr_quartile;


-- ----------------------------------------------------------------------------
-- Q11 · P5b — cancel rate by number of special_requests
-- ----------------------------------------------------------------------------
SELECT
    total_of_special_requests AS special_requests,
    ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
    SUM(is_canceled)                 AS cancellations,
    COUNT(*)                         AS bookings
FROM city
GROUP BY total_of_special_requests
ORDER BY total_of_special_requests;


-- ----------------------------------------------------------------------------
-- Q12 · P5c — 0 requests vs 1+ (rate, share of volume, share of cancellations)
--   Finding: 0 = 38.36% vs 1+ = 21.99% (1.74x); 0 = 49% of volume and
--   63% of cancellations.
-- ----------------------------------------------------------------------------
SELECT
    CASE WHEN total_of_special_requests = 0 THEN '0' ELSE '1+' END AS special_requests,
    ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
    SUM(is_canceled)                 AS cancellations,
    COUNT(*)                         AS bookings,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM city), 2)                 AS pct_of_volume,
    ROUND(SUM(is_canceled) * 100.0 / (SELECT SUM(is_canceled) FROM city), 2) AS pct_of_cancellations
FROM city
GROUP BY special_requests
ORDER BY special_requests;


-- ----------------------------------------------------------------------------
-- Q13 · P6a — cancel rate by is_repeated_guest
--   Finding: repeat guest = 11.35% (and they are only ~3% of volume).
-- ----------------------------------------------------------------------------
SELECT
    is_repeated_guest,
    ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
    SUM(is_canceled)                 AS cancellations,
    COUNT(*)                         AS bookings
FROM city
GROUP BY is_repeated_guest
ORDER BY is_repeated_guest;


-- ----------------------------------------------------------------------------
-- Q13b · P6a — cancel rate by previous_cancellations (0, 1, 2+)
--   Finding: 1 prior = 80.35% ; anomaly: 2+ prior = 15.24% (n=210, low).
-- ----------------------------------------------------------------------------
SELECT
    CASE
        WHEN previous_cancellations = 0 THEN '0'
        WHEN previous_cancellations = 1 THEN '1'
        ELSE '2+'
    END AS prev_cancellations_band,
    ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
    SUM(is_canceled)                 AS cancellations,
    COUNT(*)                         AS bookings
FROM city
GROUP BY prev_cancellations_band
ORDER BY prev_cancellations_band;


-- ----------------------------------------------------------------------------
-- Q14 · P6b — cross previous_cancellations x deposit_type
--   Is the "1 prior" group just another face of Non Refund, or independent?
--   Finding: 1 prior with No Deposit = 75.68% (n=777) -> INDEPENDENT of P4.
-- ----------------------------------------------------------------------------
SELECT
    CASE
        WHEN previous_cancellations = 0 THEN '0'
        WHEN previous_cancellations = 1 THEN '1'
        ELSE '2+'
    END AS prev_cancellations_band,
    deposit_type,
    ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
    SUM(is_canceled)                 AS cancellations,
    COUNT(*)                         AS bookings
FROM city
GROUP BY prev_cancellations_band, deposit_type
ORDER BY prev_cancellations_band, bookings DESC;


-- ----------------------------------------------------------------------------
-- Q15 · HIGHEST-RISK CROSS — Online TA x lead_time > 90  (PHASE 5 HEADLINE)
--   Finding: 44.70% cancellation (3.1x the 14.37% floor), 23% of volume
--   and 34% of ALL cancellations. Signals COMPOUND, they don't just add up.
-- ----------------------------------------------------------------------------
SELECT
    CASE WHEN market_segment = 'Online TA' THEN 'Online TA' ELSE 'Rest' END
        || ' · ' ||
    CASE WHEN lead_time > 90 THEN 'lead >90' ELSE 'lead 0-90' END AS group_label,
    ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
    SUM(is_canceled)                 AS cancellations,
    COUNT(*)                         AS bookings
FROM city
WHERE market_segment IS NOT NULL
GROUP BY group_label
ORDER BY cancel_rate_pct DESC;
