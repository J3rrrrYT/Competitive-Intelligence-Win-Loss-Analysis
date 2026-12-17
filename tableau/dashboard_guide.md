# Tableau Public for Mac

1. Connect to Text File → [deals](../data/processed/deals.csv). Add [interviews](../data/surveys/interviews.csv) as a second connection. Relate logical tables on opportunity_id, one-to-one with some records matching. Avoid an inner join that would retain only respondents.
2. Set created and closed to Date. Keep identifiers, band and position as dimensions. Ensure premium, margin and discount are decimals in percentage points. Keep blank prices null. Create integer parameters Recovery (0–20, default 3) and Cut (0–25, default 5), step 1. Add [calculated fields](calculated_fields.md).
3. Build one worksheet per mark group below. For horizontal bars place category on Rows and measure on Columns. Label marks and add Decisions to tooltips. Use outcome exclusions only where indicated. Keep outcome off the Detail shelf on rate charts.
4. Assemble four fixed 1440 × 900 dashboards. Use a vertical filter container at left, tiled KPI strip and two chart columns. Use navy headings, white canvas and teal bars with rust for losses. Show created as a range, industry, region, competitor, service and segment as dropdowns. Apply to all worksheets using the data source. Set navigation buttons between dashboards.
5. Check each page against the [actual previews](../screenshots). Save locally as a packaged workbook where available. Publishing to Tableau Public makes underlying data public.

Page | Worksheet construction
---|---
Executive | Put Win Rate, Won INR, Lost INR, Days, Gross Margin and Bids on separate Text sheets. Draw a line with continuous Close Month on Columns and Win Rate on Rows, excluding null months. Use a stacked bar of Bids by outcome excluding Open. Add two horizontal Win Rate bars for industry and region. Annotate the full-sample banking result.
Competition | Put competitor on Rows and Measure Names across Columns with Wins, Losses, Win Rate, Pairs, Premium Rate and Threat Rank as Measure Values. Compute rank down the table. Add a zero-centred premium bar and two competitor × reason highlight tables coloured by Wins or Losses, filtered to the corresponding outcome.
Pricing | Use position on Columns excluding Unknown and Win Rate on Rows. Cluster Win Rate and Gross Margin with band then Measure Names on Columns and Measure Values on Rows. Manually order bands by lower bound. Show both parameter controls next to Pilot Sales and Pilot Profit text sheets. Explain fixed cost and proportional recovery.
Customer | Sort separate Won and Lost reason bars by Bids after filtering outcome. Chart factor by Decisions. Stack Bids by theme with outcome on Colour excluding Open. Add a text table of interview expectation, pricing and response keyed by interview ID. Add a note proposing sector demos and sponsor assignment.

Validate 9,368 decisions and 43.18% conversion. Filtering competitor to PineArc should give 2,432 decisions. Restore All and set Recovery to zero to test both pilot fields.
