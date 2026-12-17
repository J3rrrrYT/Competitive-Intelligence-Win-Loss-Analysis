-- Fresh schema, synthetic records only. Stop on any existing object.
CREATE DATABASE p5_avelin CHARACTER SET utf8mb4;
USE p5_avelin;
CREATE TABLE deals (
 opportunity_id CHAR(6) PRIMARY KEY, client_id CHAR(5), industry VARCHAR(32), region VARCHAR(12),
 segment VARCHAR(20), service VARCHAR(24), created DATE NOT NULL, closed DATE, cycle_days INT,
 competitor VARCHAR(32), original BIGINT, price BIGINT, competitor_price BIGINT,
 discount DECIMAL(6,2), cost BIGINT, margin DECIMAL(10,4), outcome ENUM('Won','Lost','Open') NOT NULL,
 reason VARCHAR(48), factor VARCHAR(32), quality INT, relationship INT, team VARCHAR(20),
 feedback VARCHAR(200), source VARCHAR(16), premium DECIMAL(12,6), band VARCHAR(20),
 position VARCHAR(16), theme VARCHAR(24), CHECK(price>0), CHECK(competitor_price>0),
 INDEX(closed,competitor));
CREATE TABLE interviews (
 opportunity_id CHAR(6) PRIMARY KEY, source VARCHAR(16), pricing VARCHAR(48), service_rating INT,
 advantage VARCHAR(24), expectation VARCHAR(60), response VARCHAR(250),
 FOREIGN KEY(opportunity_id) REFERENCES deals(opportunity_id));
