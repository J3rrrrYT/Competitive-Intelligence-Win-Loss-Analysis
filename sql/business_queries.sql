USE p5_avelin;
-- 01 Executive reconciliation
SELECT (SELECT COUNT(*) FROM deals) total,COUNT(*) decisions,SUM(won) wins,SUM(1-won) losses,
 AVG(won)*100 win_rate,AVG(1-won)*100 loss_rate,SUM(booked) bookings,SUM(price-booked) lost_value,
 AVG(NULLIF(booked,0)) avg_size,AVG(cycle_days) days_avg,AVG(discount) discount_avg,
 COUNT(premium) matched,AVG(premium) premium_avg,100*SUM(gross_profit)/SUM(booked) margin_pct FROM decisions;
-- 02 Trend and adjacent periods
SELECT *,win_rate-LAG(win_rate) OVER(ORDER BY period_id) change_pp,
 LEAD(bookings) OVER(ORDER BY period_id) next_bookings FROM monthly ORDER BY period_id;
-- 03 Calendar quarters
SELECT YEAR(closed),QUARTER(closed),COUNT(*),AVG(won),SUM(booked) FROM decisions GROUP BY 1,2 ORDER BY 1,2;
-- 04 Rank competitive threat by conversion and exposure
SELECT *,RANK() OVER(ORDER BY win_rate) threat,DENSE_RANK() OVER(ORDER BY exposed DESC) value_rank FROM rivals;
-- 05 Which industries outperform?
SELECT industry,COUNT(*),AVG(won),SUM(booked) FROM decisions GROUP BY industry HAVING AVG(won)>(SELECT AVG(won) FROM decisions);
-- 06 Pricing position on matched deals
SELECT position,COUNT(*),AVG(price),AVG(competitor_price),AVG(won) FROM decisions WHERE competitor_price IS NOT NULL GROUP BY position;
-- 07 Discount economics
SELECT band,COUNT(*),AVG(won),SUM(gross_profit)/NULLIF(SUM(booked),0) gm FROM decisions GROUP BY band;
-- 08 Loss drivers by rival
WITH counts AS (SELECT competitor,reason,COUNT(*) n FROM decisions WHERE won=0 GROUP BY competitor,reason),
 ranked AS (SELECT *,DENSE_RANK() OVER(PARTITION BY competitor ORDER BY n DESC) seq FROM counts)
SELECT * FROM ranked WHERE seq<=2;
-- 09 Win drivers
SELECT reason,COUNT(*),SUM(booked) FROM decisions WHERE won=1 GROUP BY reason ORDER BY 2 DESC;
-- 10 Buyer priorities
SELECT factor,COUNT(*),AVG(won),AVG(premium) FROM decisions GROUP BY factor;
-- 11 Region split
SELECT region,SUM(CASE WHEN won=1 THEN 1 ELSE 0 END) wins,SUM(1-won) losses,AVG(won) FROM decisions GROUP BY region;
-- 12 Service economics
SELECT service,SUM(gross_profit),SUM(booked),AVG(cycle_days) FROM decisions GROUP BY service;
-- 13 Survey contrasts
SELECT outcome,advantage,COUNT(*),AVG(service_rating) FROM interviews JOIN decisions USING(opportunity_id) GROUP BY outcome,advantage;
-- 14 Evidence gaps
SELECT competitor,outcome,COUNT(competitor_price)/COUNT(*) coverage FROM decisions GROUP BY competitor,outcome;
-- 15 Open pipeline
SELECT segment,COUNT(*),SUM(price),AVG(DATEDIFF('2026-11-30',created)) age_days FROM deals WHERE outcome='Open' GROUP BY segment;
-- 16 Relationship gradient
SELECT relationship,AVG(won),COUNT(*) FROM decisions GROUP BY relationship ORDER BY 1;
-- 17 Within-service proposal quality
SELECT service,quality>=8 AS strong,COUNT(*),AVG(won) FROM decisions GROUP BY 1,2;
-- 18 Cycle complexity
SELECT segment,outcome,AVG(cycle_days) FROM decisions GROUP BY segment,outcome;
-- 19 Client follow-up after a win
WITH history AS (SELECT client_id,closed,won,LAG(won) OVER(PARTITION BY client_id ORDER BY closed,opportunity_id) prior_win FROM decisions)
SELECT prior_win,COUNT(*),AVG(won) FROM history WHERE prior_win IS NOT NULL GROUP BY prior_win;
-- 20 Simulate capturing 3% of price-loss value at a 5% concession with unchanged costs
SELECT SUM(price)*.03*.95 potential_bookings,SUM(.95*price-cost)*.03 potential_gp FROM decisions WHERE reason='Higher price';
-- 21 Low-margin wins
SELECT team,COUNT(*),SUM(booked) FROM decisions WHERE won=1 AND margin<20 GROUP BY team;
-- 22 Text themes
SELECT theme,COUNT(*),AVG(won) FROM decisions GROUP BY theme;
