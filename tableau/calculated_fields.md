# Tableau calculations

Create each named field separately using Deals. Use the actual CSV field names if Tableau prettifies headers. Format ratios as percentages.

Name | Expression
---|---
Bids | COUNTD([opportunity_id])
Wins | SUM(IIF([outcome]='Won',1,0))
Losses | SUM(IIF([outcome]='Lost',1,0))
Decisions | [Wins]+[Losses]
Win Rate | IF [Decisions]>0 THEN [Wins]/[Decisions] END
Loss Rate | IF [Decisions]>0 THEN [Losses]/[Decisions] END
Won INR | SUM(IF [outcome]='Won' THEN [price] ELSE 0 END)
Lost INR | SUM(IF [outcome]='Lost' THEN [price] ELSE 0 END)
Mean Deal | IF [Wins]>0 THEN [Won INR]/[Wins] END
Days | AVG([cycle_days])
Mean Discount | AVG(IF [outcome]!='Open' THEN [discount]/100 END)
Pairs | COUNT(IF [outcome]!='Open' THEN [competitor_price] END)
Premium Rate | AVG(IF [outcome]!='Open' THEN [premium]/100 END)
Gross Profit | SUM(IF [outcome]='Won' THEN [price]-[cost] ELSE 0 END)
Gross Margin | IF [Won INR]>0 THEN [Gross Profit]/[Won INR] END
Threat Rank | RANK_DENSE([Win Rate],'asc')
Close Month | DATETRUNC('month',[closed])
Close Quarter | DATETRUNC('quarter',[closed])
Pilot Sales | SUM(IF [reason]='Higher price' AND [outcome]='Lost' THEN [price] ELSE 0 END)*[Recovery]/100*(1-[Cut]/100)
Pilot Profit | [Pilot Sales]-SUM(IF [reason]='Higher price' AND [outcome]='Lost' THEN [cost] ELSE 0 END)*[Recovery]/100
