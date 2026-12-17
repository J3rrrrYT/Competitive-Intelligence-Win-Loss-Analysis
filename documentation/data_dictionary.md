# Synthetic data dictionary

One row per bid. Raw fields end at source. Surveys reuse opportunity_id and source and add the last five fields. Dates use ISO format. Blank means unavailable.

Field | Meaning
---|---
opportunity_id | Unique bid identifier
client_id | Account key, may repeat
industry | Client sector
region | Indian sales territory
segment | Account size tier
service | Proposed technology service
created | Bid creation date
closed | Decision date, blank when open
cycle_days | Calendar days from creation to decision
competitor | Principal alternative supplier
original | List proposal INR
price | Final Avelin quote INR
competitor_price | Like-for-like alternative INR when known
discount | Reduction from original, percentage points
cost | Estimated delivery expense INR
margin | Potential gross margin at quote, percentage points
outcome | Won, Lost or Open
reason | Primary coded outcome explanation
factor | Buyer priority recorded during pursuit
quality | Proposal assessment, 1 low to 10 high
relationship | Account familiarity, 1 low to 10 high
team | Pursuit team
feedback | Simulated decision comment
source | Synthetic data flag
premium | Avelin premium in percentage points on known pairs
band | Discount interval in percent, lower inclusive
position | Below -5%, parity within 5%, above +5% or unknown
theme | Keyword topic assigned to feedback
pricing | Perceived price versus alternative
service_rating | Perceived bid service, 1 low to 5 high
advantage | Perceived rival edge
expectation | Requested improvement
response | Simulated survey comment
