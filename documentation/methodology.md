# Measurement guide

Avelin Advisory is a fictional Indian technology consultancy selling cloud, analytics, security, ERP and automation work. Each proposal faces one primary rival. For this simulation a loss means the rival wins. Real procurement data should also allow multiple bidders, cancelled projects and undecided buyers.

## How the sample works

Seed 501 controls NumPy generation and the separate Pandas draw. Opportunities arrive across 730 calendar days. Clients can return with the same sector, region and size. Services, client size and random variation shape list value. Enterprise and ERP bids usually take longer. A gamma-distributed cycle sets the prospective decision date. Bids crossing 30 November 2026 are open. No future decision or outcome-dependent text is exported for them.

List price uses a lognormal base multiplied by a noisy markup. The final fee rounds the discounted price to the nearest rupee. Rival quotes use the same underlying scope with rival-specific price positioning. Delivery cost is a varying fraction of list. Competitive pressure affects both discounts and conversion. A logistic probability combines price gap, preference for price, rival specialism, proposal and relationship scores, industry, time and pressure. A random draw permits exceptions. The model encodes a scenario and cannot establish real buyer behaviour.

Reasons combine buyer priority, price gap, scores, rival fit and random noise. One templated comment follows the coded issue. The first matched keyword assigns fee to Price, demo to Expertise, team to Trust, rollout to Speed and support to Support. These perfect template matches would require manual quality checks on real free text. Survey responses are simulated for 300 randomly sampled decisions. Service ratings use proposal quality plus noise. Reported perceptions can exist without a published rival quote. Neither comments nor interviews independently validate the model.

## KPI reference

Measure | Calculation and interpretation
---|---
Total opportunities | Count unique opportunity IDs, including Open
Closed opportunities | Count Won plus Lost, used for every decision denominator
Won and lost | Count each respective outcome
Win and loss rates | Won or Lost divided by closed, multiplied by 100
Won contract value | Sum final winning quotes. This is booked value before delivery
Lost opportunity value | Sum Avelin's final losing quotes. It measures exposure, with no guarantee of recovery
Average deal size | Won value divided by wins
Average cycle | Arithmetic mean calendar days from creation to decision
Discount | Per row, 100 × (original − unrounded final) / original. Report the mean assigned discount across decisions. Rounding final INR causes small differences
Price premium | Per comparable quote, 100 × (price / competitor_price − 1). Average these percentages with equal bid weights. Positive means Avelin is higher
Matched coverage | Known positive competitor quotes on decisions divided by decisions
Price position | Below if premium < −5%, parity from −5% to +5% inclusive, Above if > +5%. Missing pairs are Unknown
Margin | Row estimate is 100 × (price − cost) / price. Portfolio gross margin is 100 × sum(price − cost) on wins / won value. Excludes overheads and tax
Competitor and industry conversion | Recompute win rate within each group. Lowest Avelin rate ranks as strongest rival. Ranking measures difficulty, not market share
Monthly and quarterly | Group decisions by calendar close month or quarter. Sum values and counts then recompute rates. December 2024 has no inherited pipeline. Q4 2024 and Q4 2026 are incomplete
Top reasons | Rank counts within outcome. For single labels resolve ties alphabetically
Cycle and discount bands | Cycle intervals end at 30, 60 and 90 days inclusive. Discounts change bands at 5%, 10% and 15%, inclusive at the lower bound

Rates in exports are percentage points. Empty denominators produce no rate. One crore equals 10 million INR. The dashboard filters creation cohorts first. A closed-only grouped export shows closed volume in both total and decisions. The portfolio file includes open rows in total.

## Quality and sensitivity

The raw file has no duplicate IDs. Structural blanks on 632 open rows are expected. Of 3,251 missing rival quotes, 3,041 are closed. Quotes appear on 2,523 of 4,045 wins and 3,804 of 5,323 losses. Missingness therefore differs by result. The mean observed premium of 5.51% applies only to the 6,327 pairs. Check coverage by rival and segment before any price change. The comparison assumes equal scope, currency, taxes and term. In production validate all four with source documents.

Follow the chain from [field definitions](data_dictionary.md) to [analysis](../notebooks/competitive_intelligence.ipynb) and [MySQL control totals](mysql_validation.tsv). Inspect monthly and quarterly counts before comparing periods. Check censored recent cohorts again after bids mature. For repeated clients, use client-level randomisation and account for correlated outcomes in uncertainty estimates.
