# Business task

Definition of the business problem, the questions that guide the analysis, and its scope. It is the project's starting point (the *Ask* phase of the Google Data Analytics process): what we want to answer and why, before touching the data.

## Context

The **City Hotel** is an urban hotel in Lisbon that, between July 2015 and August 2017, canceled **30.07% of its 53,050 bookings** (3 in 10). Every cancellation is a room resold late or left empty: it affects revenue, the overbooking policy, and staff planning. The business needs to know **which bookings are most at risk of being canceled and why** in order to act ahead of time.

## Business task (in one sentence)

Identify the factors that most influence booking cancellations at the City Hotel (Lisbon) and turn them into actionable recommendations to reduce the cancellation rate and improve occupancy forecasting.

## Stakeholders

| Stakeholder | Role | Main interest |
|---|---|---|
| Hotel Manager | Management | Maintain occupancy ≥ 80% year-round. |
| Revenue Manager | Pricing / revenue | Adjust overbooking and price based on cancellation risk. |
| Front Desk / Operations | Operations | Plan staffing based on the actual expected occupancy. |

## Guiding questions

| # | Question | What decision it supports | Metric | Columns |
|---|---|---|---|---|
| 1 | What is the cancellation rate, and how does it vary by month? | Where to reinforce overbooking / policies | % of `is_canceled` | `is_canceled`, `arrival_date_month` |
| 2 | Does lead time predict cancellation? | When to require a guarantee / deposit | cancel rate by band | `lead_time`, `is_canceled` |
| 3 | Which segment or channel cancels most? | Where to adjust terms by channel | cancel rate by group | `market_segment`, `distribution_channel` |
| 4 | Is deposit type associated with cancellation? | Whether to condition the guarantee on risk | cancel rate by type | `deposit_type` |
| 5 | Do price (ADR) or special requests relate to canceling? | Pricing / risk detection | cancel rate by band | `adr`, `total_of_special_requests` |
| 6 | Do customer signals (repeat guest, previous cancellations) predict cancellation? | Whom to prioritize / require a guarantee from | cancel rate by group | `is_repeated_guest`, `previous_cancellations` |

> Question 6 was formalized during the analysis phase out of the "customer signals" scope; that is why the analysis, the presentation, and the recommendations refer to 6 questions.

Each question is answered in the `03_analyze.ipynb` notebook and in `sql/04_analyze.sql` (18 queries: Q0–Q15, with sub-analyses Q8b and Q13b).

## Success metrics

- Quantify the overall cancellation rate and by season, segment, and channel.
- Identify and quantify the 3 or more factors most associated with canceling.
- Deliver 3 or more actionable recommendations, each tied to a finding.

## Scope

**What this analysis DOES answer**
- Descriptive and correlational analysis of cancellation: overall rate and by month, lead time, channel/segment, deposit, price (ADR), special requests, and customer signals.
- Focus on the City Hotel (urban, Lisbon). Period: July 2015 – August 2017.
- Actionable recommendations tied to findings.

**What it does NOT answer (out of scope)**
- A formal predictive or machine-learning model: it measures association, not prediction.
- Causation: association ≠ causation.
- Pricing/revenue optimization or an overbooking algorithm.
- Current or post-2017 demand (pre-COVID data).
