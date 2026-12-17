USE p5_avelin;
CREATE VIEW decisions AS
SELECT *, outcome='Won' AS won, IF(outcome='Won',price,0) AS booked,
 IF(outcome='Won',price-cost,0) AS gross_profit, DATE_FORMAT(closed,'%Y-%m') AS period_id
FROM deals WHERE outcome IN ('Won','Lost');
CREATE VIEW monthly AS SELECT period_id, COUNT(*) AS n, SUM(booked) AS bookings,
 AVG(won)*100 AS win_rate FROM decisions GROUP BY period_id;
CREATE VIEW rivals AS SELECT competitor, COUNT(*) AS n, AVG(won)*100 AS win_rate,
 SUM(price-booked) AS exposed, AVG(premium) AS gap_pct, COUNT(premium) AS matched
FROM decisions GROUP BY competitor;
