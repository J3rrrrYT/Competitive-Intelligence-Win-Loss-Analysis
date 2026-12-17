# Power BI Desktop build guide

This is a specification for a Windows authoring session. No PBIX is supplied.

1. Get Data → Text/CSV. Choose the two files in [the model](data_model.md), UTF-8 and comma. Select Transform Data. Name queries Deals and Interviews.
2. In Power Query, promote the first row once and remove any incorrect automatic type step. Trim text fields. Keep IDs as text. Replace empty strings with null in closed, reason, feedback, theme, cycle_days, competitor_price and premium. Never replace an unknown price with zero.
3. Set created and closed to Date using ISO yyyy-MM-dd. Use whole numbers for original, price, competitor_price, cost, cycle_days, quality, relationship and service_rating. Use Decimal Number for premium, margin and discount. Keep band and position as text. Check column quality on the entire set for errors. Check 10,000 distinct deal IDs and 300 interview IDs before Close & Apply.
4. Build [relationships and four tables](data_model.md). Use New Measure for each expression in [DAX](dax_measures.txt). Avoid summing row margins. Create a calculated column `BandOrder = SWITCH(Deals[band],"<5",1,"5 to <10",2,"10 to <15",3,4)` and sort band by it.
5. Create four 1440 × 900 pages with white backgrounds, navy #133052 headings, teal #007E75 series and rust #B35430 for losses. Reserve 220 px on the left for six synced slicers. Use Calendar Date between, then Deals industry, region, competitor, service and segment dropdowns. Put cards across the top, two columns of charts below and a short interpretation at the bottom. Show closed counts in tooltips. Use visual-level filters so open bids stay in Opportunities.
6. Configure the visuals below. Fields belong to Deals unless prefixed. Sort categories by measure except dates and bands. Turn on data labels. Prevent outcome marks from filtering rate cards with Edit interactions.

Page | Visual | Axis or rows | Values and settings
---|---|---|---
Executive | Cards | none | Opportunities, Closed Bids, Win Rate, Won INR, Lost INR, Gross Margin, Mean Days
Executive | Line | CloseCalendar MonthLabel | Win Rate, hide blank, add quarter drill above month
Executive | Donut | outcome | Opportunities, exclude Open
Executive | Two bars | industry then region separately | Win Rate, Closed Bids tooltip
Executive | Text | full sample note | Banking leads, verify counts after filtering
Rivals | Matrix | competitor | Threat Rank ascending, Wins, Losses, Win Rate, Quote Pairs, Premium
Rivals | Diverging bar | competitor | Premium, zero line, Coverage tooltip
Rivals | Two matrices | competitor then reason | Wins or Losses respectively, restrict outcome to relevant status and sort counts descending
Rivals | Stacked bar | competitor | Responses by Interviews advantage
Pricing | Columns | position | Win Rate, exclude Unknown
Pricing | Clustered columns | band | Win Rate and Gross Margin, show Mean Discount tooltip
Pricing | Cards | none | Premium, Coverage, Mean Discount
Pricing | Two single-select slicers | Recovery Value, Cut Value | default 3 and 5, label as percent
Pricing | Cards | none | Potential Sales, Potential Profit, add fixed-cost assumption
Customers | Two ranked bars | reason | Losses on Lost, Wins on Won
Customers | Bar | factor | Closed Bids, Win Rate tooltip
Customers | Stacked columns | theme | Closed Bids by outcome, exclude Open
Customers | Interview table | Interviews expectation, response, pricing | service_rating without aggregation
Customers | Text | pilot proposal | Test sector proof and tiered scope, monitor profit per bid

7. Check the full selection against [control totals](../data/processed/kpis.csv). Rate columns in that file are percentage points. Check PineArc at 33.68%, scenario sales at INR 176,995,933.17 and recovery zero at zero sales. Save locally. Repoint both sources in Data Source Settings if moved.
