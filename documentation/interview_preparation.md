# Defending the case in an interview

## 60-second explanation

I built a synthetic case for an Indian technology consultancy deciding whether to lower its prices. I generated 10,000 opportunities and 300 linked buyer interviews. I checked the data in Python and reconciled the results with MySQL. The firm won 43.18% of closed bids, but only 33.68% against PineArc. On comparable bids it quoted about 15% above that rival. A blanket discount looked risky because wins with discounts of at least 15% had only about 20% gross margin. I proposed testing a lower-cost core package and a sector demo. I used a dashboard to show the trade-off. Recovering 3% of all price losses at a 5% concession would add about ₹4.33 crore in gross profit under fixed delivery costs. That is a scenario. I would use a controlled pilot to estimate the actual effect.

## Five-minute walkthrough

**Minute 1 · Frame the decision.** Imagine a sales director who hears “too expensive” after a lost bid. Finance worries that bigger discounts might reduce profit on work the firm could win anyway. I started by asking what evidence would justify changing prices. I defined one opportunity as one bid against one primary rival. I created a fictional Indian firm, five competitors and two years of synthetic data so the work could be shared without exposing client information. I included repeated clients, uncertain outcomes, missing rival prices and open bids. I also generated 300 short buyer responses to explore what a decision interview might add.

**Minute 2 · Explain the controls.** I tested IDs, dates, cost and price arithmetic and interview links. I kept 632 open opportunities in the pipeline and excluded them from win rate. That left 4,045 wins and 5,323 losses. I calculated total contract value using final quotes on wins. For gross margin I divided total estimated gross profit by won value. That gives a large contract its proper financial weight. I used SQL views to apply one decision definition consistently and checked the results against Python. The notebook shows how I explored the data. The dashboard lets someone repeat the analysis for a region, client type or service.

**Minute 3 · Show the competitive evidence.** I would open the competitive page and select PineArc. Avelin won about one in three decisions against it. On 1,656 comparable quotes Avelin priced 14.64% higher on average. Higher price explained 977 losses to PineArc. Now I would switch to CobaltGrid. Here Avelin already quoted below the rival on average, and the largest problem was a capability gap. This distinction changes the sales conversation. Against PineArc I would show a clear core price and options. Against CobaltGrid I would demonstrate the actual workflow and bring a reference from the buyer's industry.

**Minute 4 · Challenge the conclusion.** A price explanation is incomplete. Only 6,327 decisions had a comparable quote. Losses were more likely to have a known rival price, which can bias the estimate. Across the portfolio, the highest discount band won about 49% of bids compared with 41% for the lowest band. Yet won margin fell from about 32% to 20% across those groups. Clients, services and competitive pressure also differ. I cannot say that increasing discounts created the higher conversion. Sector references were the most frequent interview request. Those responses are generated from the same simulation, so I treat them as a way to develop hypotheses.

**Minute 5 · Make a recommendation.** I would ask management to fund a limited test. For the first month, log scope and price evidence and set a margin review rule. In month two, randomly assign eligible accounts to existing offers or a tiered offer with sector proof. In month three, compare gross profit per assigned bid, win rate and cycle time. Wait for open bids to mature before deciding. My dashboard shows how recovery and concessions change the opportunity. The middle scenario across all price losses produces about ₹17.70 crore in bookings and ₹4.33 crore in gross profit. It assumes spare capacity and no erosion of prior wins. The pilot would help decide whether those assumptions are reasonable.

## KPI and method notes

Use [the complete formula sheet](methodology.md) for exact definitions. In plain language, total counts every bid. Closed counts only wins and losses. Win rate is wins divided by closed and loss rate is its complement. The same calculation inside a sector or rival gives its conversion. Won value sums successful fees and lost value sums rejected fees. Average deal divides won value by wins. Cycle is mean elapsed days. Discount measures the reduction from list. Premium compares final price with a comparable alternative, divided by that alternative. Coverage is the fraction with evidence. Margin is gross profit divided by won value. Trend groups decisions by closing month or quarter. Top reasons count the most common codes separately for wins and losses.

I generated a baseline, checked the grain, separated cohorts, compared like-for-like quotes and investigated reasons within rivals. I then compared conversion with profitability and checked whether buyer requests supported a practical test. Real use cases include bid reviews, price approvals, coaching, key-account retention, competitive research and quarterly planning. Missing prices, partial periods, estimated costs, one rival per decision and simulated responses limit the conclusions.

## Tool choices

NumPy controls the random draws. Pandas handles joins, validation and grouped metrics. Matplotlib gives control over static charts and Seaborn makes grouped patterns easy to see. Jupyter keeps evidence and explanations together. MySQL demonstrates reusable queries and an independent calculation path. Streamlit runs locally on the Mac and Plotly adds hover details. Excel supports familiar formula checks. Power Query and DAX describe a repeatable Windows build. Tableau gives a Mac-friendly visual authoring route. Python-pptx keeps text and chart shapes editable. ReportLab creates consistent shareable PDFs. Git tracks revisions and pytest catches metric drift.

## 20 technical questions

1. **What is the grain?** Each deal row represents one proposal. A client can have many proposals.
2. **Why fix a seed?** It makes the same random sequence available for review with the locked dependencies.
3. **How did you detect duplicates?** I checked both repeated full rows and repeated opportunity IDs. Either needs investigation.
4. **How did you treat nulls?** I checked which fields should be empty on open rows and preserved unavailable competitor quotes.
5. **Why avoid filling missing prices with a mean?** It would invent a comparison and reduce apparent variation.
6. **How do you prevent a bad join?** Validate unique survey IDs and verify that each maps to a closed opportunity. Aggregate repeated responses before summing opportunity amounts.
7. **Why use a left join for all opportunities?** It keeps bids with no interview. An inner join is appropriate for respondent-only analysis.
8. **How is price premium calculated?** Divide our fee by the rival fee, subtract one and multiply by 100. A fee of 110 versus 100 gives 10%.
9. **Why average individual premiums?** That gives each comparable bid one vote. A ratio of sums would give larger quotes more influence.
10. **How did you check dates?** I recalculated the difference between closing and creation dates and checked the study limits.
11. **Why use a SQL view?** It makes the same closed population and profit logic available to several queries.
12. **What does a CTE do here?** It counts reasons by rival before a second step ranks the counts.
13. **How do RANK and DENSE_RANK differ?** Ties of first place give next ranks of three and two respectively.
14. **How do LAG and LEAD help?** They let me compare the current month with its adjacent rows after ordering by month.
15. **How do you avoid averaging rates incorrectly?** Sum the numerators and denominators and divide once at the chosen level.
16. **How does feedback classification work?** A small dictionary maps words such as fee and demo to topics. Real comments need a labelled evaluation sample and a fallback.
17. **What is leakage in a prediction model?** Using information unavailable when scoring. I would exclude outcome reasons and post-decision comments from predictors.
18. **What is the dashboard date logic?** Filter by bid creation first. Chart the selected decisions by close date.
19. **How did you verify the workbook?** I checked formula cells and compared stored results with Python, including monthly and competitor tables. Native Excel recalculation still needs review.
20. **How do you reproduce the work?** Install the lock file, run the rebuild, run SQL on a fresh schema and compare results with the stored controls.

## 20 business and consulting questions

1. **What decision does the case support?** Whether to test targeted offers before changing list prices.
2. **Who is the most difficult competitor?** PineArc has the lowest Avelin conversion and the largest value of lost quotes.
3. **Are prices too high?** The evidence varies by competitor. Investigate PineArc first and verify scope.
4. **Why avoid a general discount?** It can reduce profit on existing wins and leave technical objections unresolved.
5. **What is your strongest non-price finding?** Capability gaps explain 1,141 losses. A sector demo is a concrete response.
6. **Which industry would you pursue?** Banking leads at 50.24%. I would check available demand and delivery capacity before adding staff.
7. **Would you leave retail?** No. At 38.01% conversion I would first check segment mix and acquisition costs.
8. **How would you respond to a cheaper quote?** Ask which deliverables are essential and compare exclusions before offering a smaller scope.
9. **How would you handle an incumbent?** Introduce a sponsor, demonstrate continuity and agree a migration plan with the client.
10. **How would you protect retention?** Review prior winners before renewal and record account risks and next-bid outcomes.
11. **Can a lost quote be counted as revenue?** No. It measures potential exposure at our quoted fee.
12. **What makes an interview useful?** Ask for the deciding trade-off and what evidence would have changed the decision. Separate the buyer's words from the seller's interpretation.
13. **How would you reduce response bias?** Sample both outcomes and compare respondents with all decisions by deal size, rival and region.
14. **Which metric should lead the pilot?** Gross profit per assigned bid captures both conversion and the cost of concessions.
15. **What if win rate rises and profit falls?** Pause expansion, examine discounts and delivery cost, and redesign the offer.
16. **How would you measure causal impact?** Randomly assign comparable accounts before quoting, keep a control and follow both groups until mature.
17. **How would you handle long sales cycles?** Report interim pipeline separately and allow longer follow-up, especially for enterprise clients.
18. **What could invalidate the scenario?** Repricing existing wins, higher delivery cost, low recovery or limited staff could remove the benefit.
19. **How would you brief a director in one sentence?** Test a scoped PineArc offer, protect margin and improve evidence collection before scaling.
20. **What would you do with real data?** Verify permissions, remove personal identifiers, link realised delivery costs and independently sample decision makers.

## Resume bullets

- Built a synthetic competitive intelligence case covering 10,000 consulting bids, five rivals and 300 simulated interviews using Python and MySQL.
- Developed a four-view Streamlit dashboard and an Excel report to analyse conversion, price gaps and margin across 9,368 closed opportunities.
- Modelled a hypothetical ₹4.33 crore gross-profit scenario and translated the analysis into five competitor battle cards and a 90-day pilot proposal.
