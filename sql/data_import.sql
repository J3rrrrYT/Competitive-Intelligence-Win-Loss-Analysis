USE p5_avelin;
LOAD DATA LOCAL INFILE 'data/processed/deals.csv' INTO TABLE deals
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"' LINES TERMINATED BY '\n' IGNORE 1 LINES
(opportunity_id,client_id,industry,region,segment,service,created,@c,@days,competitor,original,price,
 @p,discount,cost,margin,outcome,@r,factor,quality,relationship,team,@f,source,@gap,band,position,@theme)
SET closed=NULLIF(@c,''),cycle_days=NULLIF(@days,''),competitor_price=NULLIF(@p,''),
 reason=NULLIF(@r,''),feedback=NULLIF(@f,''),premium=NULLIF(@gap,''),theme=NULLIF(@theme,'');
SHOW WARNINGS LIMIT 5;
LOAD DATA LOCAL INFILE 'data/surveys/interviews.csv' INTO TABLE interviews
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"' LINES TERMINATED BY '\n' IGNORE 1 LINES;
SHOW WARNINGS LIMIT 5;
