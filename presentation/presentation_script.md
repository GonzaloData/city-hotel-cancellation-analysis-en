# Presentation script

Narrative structure of the results deck (`City_Hotel_cancellations.pptx`), aimed at a non-technical audience. It documents the slide order, the message (headline) of each one and the data that backs it. All figures come from `sql/04_analyze.sql`.

## Visual principles (McCandless)

- Every visual carries a name + the insight as its headline (e.g. "Online TA cancels 36%", not "Cancellation by segment").
- A single accent color for what matters (high risk); everything else in gray. Colorblind-safe palette.
- The 5-second rule: if the slide can't be understood in 5 s, there's too much text.
- Consistent scale across comparable charts.
- Baseline always visible: City Hotel, 53,050 bookings, 30.07% cancellation rate.

## Narrative arc

Problem → clues (who and when) → the twist (the figure that misled) → the reveal (selection, not causation) → climax (the highest-risk profile) → recommendations → close and limitations.

## Slides

**1 · Title slide.** Title "Who cancels at the City Hotel — and why?". Subtitle: cancellation drivers across 53,050 bookings, Jul 2015 – Aug 2017.

**2 · Agenda.** Five blocks: the problem · what we found · the twist and what it reveals · recommendations · next steps.

**3 · The problem.** Headline: "3 in 10 City Hotel bookings are canceled". 30.07% of 53,050 bookings (2015–2017). Every cancellation is a room resold late or left empty. Visual: big number 30.07% or canceled vs. not-canceled donut. (Source: Q1.)

**4 · Method.** Headline: "53,050 bookings · 6 questions · SQL on DuckDB". A single urban hotel in Lisbon; clean, documented data; analysis by segment, lead time, deposit, price (ADR), special requests and customer signals. Emphasis on reproducibility: all queries in the repo.

**5 · The sales channel.** Headline: "Online TA cancels 36% — and drives 79% of all cancellations". Horizontal bars by `market_segment`, descending order, Online TA in the accent color. Data: Online TA 36.10% (n=34,743) · Groups 33.87% (n=2,619) · Aviation 19.91% (n=226) · Offline TA/TO 17.35% · Direct 16.43% · Corporate 11.86% · Complementary 10.62%. Small groups (Groups, Aviation) aren't comparable to the big ones: the base matters. (Source: Q4, Q6.)

**6 · Lead time.** Headline: "The earlier the booking, the more it cancels: from 11% to 45%". Monotonic relationship by band; sharp jump beyond 90 days. Data: 0-7 = 10.51% · 8-30 = 27.86% · 31-90 = 33.17% · 91-180 = 36.72% · 180+ = 44.87%. (Source: Q3.)

**7 · The twist.** Headline: "The figure that looked like the answer: Non Refund rates cancel 97%". By deposit type, Non Refund cancels 97.16% vs. 29% with no deposit. Data: Non Refund 97.16% (n=844) · Refundable 66.67% (n=15) · No Deposit 28.98% (n=52,191). (Source: Q8.) Kept separate from slide 8 to build the contrast.

**8 · The reveal (association ≠ causation).** Headline: "It's not the deposit: these are bookings made ~6 months ahead". Non Refund bookings have a lead-time median of 198.5 days (vs. 49 for the rest) and are 91% Groups + Offline TA/TO: a self-selected long-lead-time group, not a deposit effect. Data: lead-time median → Non Refund 198.5 d · Refundable 52.0 d · No Deposit 49.0 d. (Source: Q9, Q8b.)

**9 · Signal: special requests.** Headline: "With no special requests, cancellation nearly doubles (38% vs. 22%)". 0 requests → 38.36% (49% of volume and 63% of cancellations) vs. 1+ → 21.99% (1.74×). (Source: Q12.)

**10 · Climax: the cross.** Headline: "The highest-risk profile: Online TA + booked >90 days ahead = 45%". Combining the two strong signals, the rate rises to 44.70%, 3.1× the lowest-risk group (14.37%). 2×2 matrix (segment × lead time), color = cancel rate. Data: Online TA·>90 = 44.70% (n=12,122) · Online TA·0-90 = 31.49% · Rest·>90 = 28.36% · Rest·0-90 = 14.37% (n=12,747). (Source: Q15.)

**11 · What it means for the business.** Headline: "That single profile = 23% of bookings, but 34% of all cancellations". Acting on that group alone tackles a third of the problem with less than a quarter of the volume. Data: 12,122 / 53,050 = 22.8% of volume · 5,419 / 15,953 = 34.0% of cancellations. (Source: Q15.)

**12 · Recommendations.** (1) Staggered confirmation for Online TA booked >90 days ahead (reminders at 60 and 30 days). (2) Encourage pre-arrival engagement (special requests, upgrades, online check-in). (3) Risk-based guarantee, not a blanket Non Refund policy: the deposit is not causal.

**13 · Next steps.** A/B test the reminder on the risk segment · capture the cancellation date to separate early from late cancellations · add more years and hotels to validate the pattern.

**14 · Limitations.** A single hotel (City Hotel, Lisbon) · 26 months (Jul 2015 – Aug 2017), pre-COVID · association, not causation · Non Refund not causally assessable (selection) · ADR as a price proxy.

**15 · Appendix (support and reproducibility).** Link to the Tableau Public dashboard · GitHub repo · `sql/04_analyze.sql` and `notebooks/03_analyze.ipynb` · secondary signal: one previous cancellation = 80.35%, independent of the deposit (Q13b, Q14) · dataset citation (Antonio, de Almeida & Nunes, 2019; City Hotel = Lisbon).
