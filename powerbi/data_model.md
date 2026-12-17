# Import model

Use the shared [deals CSV](../data/processed/deals.csv) and [buyer CSV](../data/surveys/interviews.csv). These are the same files used in Tableau and Python. The other processed files are control totals, never append them to Deals.

* Deals has one row per opportunity. Keep descriptive columns here. Calendar[Date] 1 → * Deals[created] is active, single direction. Use Calendar for the cohort slicer.
* CloseCalendar[Date] 1 → * Deals[closed] is active, single direction. Leave its slicer off the canvas. Use its month or quarter on trend axes. Null closes map to the blank member.
* Deals[opportunity_id] 1 → * Interviews[opportunity_id] is active and single direction. Set the many side manually to allow future repeat interviews. This sample has at most one interview per deal. Disable automatic bidirectional relationships.
* Recovery and Cut have no relationships. Place measures on Deals. Hide technical keys from report consumers.

Create the following calculated tables separately and mark both calendars as date tables using Date.

```dax
Calendar =
ADDCOLUMNS(
 CALENDAR(DATE(2024,12,1), DATE(2026,11,30)),
 "Year", YEAR([Date]), "MonthKey", YEAR([Date])*100+MONTH([Date]),
 "MonthLabel", FORMAT([Date],"yyyy-MM"),
 "QuarterLabel", FORMAT([Date],"yyyy") & " Q" & QUARTER([Date])
)

CloseCalendar = 'Calendar'

Recovery = GENERATESERIES(0,20,1)

Cut = GENERATESERIES(0,25,1)
```

Sort each MonthLabel by MonthKey. QuarterLabel sorts lexically. Format dates as calendar dates and monetary measures as INR. Values in the CSV are rupees, with 10,000,000 per crore.
