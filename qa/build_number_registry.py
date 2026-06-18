#!/usr/bin/env python3
"""
Build the canonical number registry from the clean CSV (City Hotel only).

This is the supervision system's source of truth: every figure cited anywhere
in the English repo must match a value recomputed here, straight from the data.
No number is taken on faith from the prose - each is re-derived from the CSV.

Usage (from repo root):
    python qa/build_number_registry.py            # writes qa/number_registry.json
    python qa/build_number_registry.py --print    # also prints a readable dump
"""
import duckdb, json, sys, os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(REPO, "data", "clean", "hotel_bookings_clean.csv")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "number_registry.json")


def build():
    con = duckdb.connect()
    con.execute(f"CREATE VIEW bookings AS SELECT * FROM '{CSV}'")
    con.execute("CREATE VIEW city AS SELECT * FROM bookings WHERE hotel='City Hotel'")
    q1 = lambda s: con.execute(s).fetchone()
    qa = lambda s: con.execute(s).fetchall()

    reg = {"base": {}, "segment": {}, "lead_time": {}, "deposit": {},
           "special_requests": {}, "risk_cross": {}, "customer_signals": {},
           "adr_quartiles": {}, "descriptives": {}, "seasonality_april": {}}

    reg["base"] = {
        "total_bookings_all_hotels": q1("SELECT COUNT(*) FROM bookings")[0],
        "total_city": q1("SELECT COUNT(*) FROM city")[0],
        "total_canceled_city": q1("SELECT SUM(is_canceled) FROM city")[0],
        "cancel_rate_pct": round(q1("SELECT AVG(is_canceled)*100 FROM city")[0], 2),
        "query": "Q0/Q1",
    }
    for seg, rate, canc, n in qa("SELECT market_segment, ROUND(AVG(is_canceled)*100,2), SUM(is_canceled), COUNT(*) FROM city WHERE market_segment IS NOT NULL GROUP BY market_segment ORDER BY 2 DESC"):
        reg["segment"][seg] = {"cancel_rate_pct": rate, "canceled": canc, "n": n, "query": "Q4"}
    ota = q1("SELECT SUM(is_canceled), COUNT(*) FROM city WHERE market_segment='Online TA'")
    all_canc = q1("SELECT SUM(is_canceled) FROM city")[0]
    all_n = q1("SELECT COUNT(*) FROM city")[0]
    reg["segment"]["_online_ta_vs_rest"] = {
        "online_ta_pct_of_all_cancellations": round(ota[0] * 100 / all_canc, 2),
        "online_ta_pct_of_volume": round(ota[1] * 100 / all_n, 2),
        "rest_cancel_rate_pct": round(qa("SELECT AVG(is_canceled)*100 FROM city WHERE market_segment IS NOT NULL AND market_segment<>'Online TA'")[0][0], 2),
        "query": "Q6/Q7 (denominator = all city cancellations -> 78.62%, headline 79%)",
    }
    for band, rate, canc, n in qa("SELECT CASE WHEN lead_time<=7 THEN '0-7' WHEN lead_time<=30 THEN '8-30' WHEN lead_time<=90 THEN '31-90' WHEN lead_time<=180 THEN '91-180' ELSE '180+' END b, ROUND(AVG(is_canceled)*100,2), SUM(is_canceled), COUNT(*) FROM city GROUP BY b ORDER BY MIN(lead_time)"):
        reg["lead_time"][band] = {"cancel_rate_pct": rate, "canceled": canc, "n": n, "query": "Q3"}
    for dep, rate, canc, n in qa("SELECT deposit_type, ROUND(AVG(is_canceled)*100,2), SUM(is_canceled), COUNT(*) FROM city GROUP BY deposit_type ORDER BY 2 DESC"):
        reg["deposit"][dep] = {"cancel_rate_pct": rate, "canceled": canc, "n": n, "query": "Q8"}
    for dep, avg, med, n in qa("SELECT deposit_type, ROUND(AVG(lead_time),1), ROUND(MEDIAN(lead_time),1), COUNT(*) FROM city GROUP BY deposit_type"):
        reg["deposit"][dep]["lead_time_avg"] = avg
        reg["deposit"][dep]["lead_time_median"] = med
    for p, rate, canc, n, vol, cpct in qa("SELECT CASE WHEN total_of_special_requests=0 THEN '0' ELSE '1+' END p, ROUND(AVG(is_canceled)*100,2), SUM(is_canceled), COUNT(*), ROUND(COUNT(*)*100.0/(SELECT COUNT(*) FROM city),2), ROUND(SUM(is_canceled)*100.0/(SELECT SUM(is_canceled) FROM city),2) FROM city GROUP BY p ORDER BY p"):
        reg["special_requests"][p] = {"cancel_rate_pct": rate, "canceled": canc, "n": n, "pct_of_volume": vol, "pct_of_cancellations": cpct, "query": "Q12"}
    for g, rate, canc, n in qa("SELECT CASE WHEN market_segment='Online TA' THEN 'Online TA' ELSE 'Rest' END||' | '||CASE WHEN lead_time>90 THEN 'lead >90' ELSE 'lead 0-90' END g, ROUND(AVG(is_canceled)*100,2), SUM(is_canceled), COUNT(*) FROM city WHERE market_segment IS NOT NULL GROUP BY g ORDER BY 2 DESC"):
        reg["risk_cross"][g] = {"cancel_rate_pct": rate, "canceled": canc, "n": n, "query": "Q15"}
    risk = q1("SELECT SUM(is_canceled), COUNT(*) FROM city WHERE market_segment='Online TA' AND lead_time>90")
    tot_nn = q1("SELECT SUM(is_canceled), COUNT(*) FROM city WHERE market_segment IS NOT NULL")
    reg["risk_cross"]["_profile_share"] = {
        "n": risk[1], "pct_of_volume": round(risk[1] * 100 / tot_nn[1], 1),
        "canceled": risk[0], "pct_of_cancellations": round(risk[0] * 100 / tot_nn[0], 1), "query": "Q15",
    }
    for rg, rate, canc, n in qa("SELECT is_repeated_guest, ROUND(AVG(is_canceled)*100,2), SUM(is_canceled), COUNT(*) FROM city GROUP BY is_repeated_guest ORDER BY is_repeated_guest"):
        reg["customer_signals"][f"repeat_guest_{rg}"] = {"cancel_rate_pct": rate, "canceled": canc, "n": n, "query": "Q13"}
    for c, rate, canc, n in qa("SELECT CASE WHEN previous_cancellations=0 THEN '0' WHEN previous_cancellations=1 THEN '1' ELSE '2+' END c, ROUND(AVG(is_canceled)*100,2), SUM(is_canceled), COUNT(*) FROM city GROUP BY c ORDER BY c"):
        reg["customer_signals"][f"prev_cancellations_{c}"] = {"cancel_rate_pct": rate, "canceled": canc, "n": n, "query": "Q13b"}
    p1nd = q1("SELECT ROUND(AVG(is_canceled)*100,2), COUNT(*) FROM city WHERE previous_cancellations=1 AND deposit_type='No Deposit'")
    reg["customer_signals"]["prev_1_no_deposit"] = {"cancel_rate_pct": p1nd[0], "n": p1nd[1], "query": "Q14"}
    for qn, lo, hi, rate, n in qa("WITH q AS (SELECT is_canceled, adr, NTILE(4) OVER (ORDER BY adr) qq FROM city) SELECT qq, ROUND(MIN(adr),2), ROUND(MAX(adr),2), ROUND(AVG(is_canceled)*100,2), COUNT(*) FROM q GROUP BY qq ORDER BY qq"):
        reg["adr_quartiles"][f"Q{qn}"] = {"adr_min": lo, "adr_max": hi, "cancel_rate_pct": rate, "n": n, "query": "Q10", "note": "NTILE ties -> reproducible within +/-0.1pp"}
    for v in ["lead_time", "adr", "total_of_special_requests"]:
        d = q1(f"SELECT ROUND(AVG({v}),2), ROUND(MEDIAN({v}),2), MIN({v}), MAX({v}), ROUND(STDDEV({v}),2) FROM city")
        reg["descriptives"][v] = {"mean": d[0], "median": d[1], "min": d[2], "max": d[3], "std": d[4], "query": "Q1"}
    for y, rate, n in qa("SELECT arrival_date_year, ROUND(AVG(is_canceled)*100,1), COUNT(*) FROM city WHERE arrival_date_month='April' GROUP BY arrival_date_year ORDER BY 1"):
        reg["seasonality_april"][str(y)] = {"cancel_rate_pct": rate, "n": n, "query": "Q2"}
    return reg


if __name__ == "__main__":
    reg = build()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=2, ensure_ascii=False)
    print(f"Wrote {OUT}")
    if "--print" in sys.argv:
        print(json.dumps(reg, indent=2, ensure_ascii=False))
