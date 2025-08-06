-- Useful queries for weather data analysis

-- Total records
SELECT COUNT(*) FROM weather;

-- List all cities
SELECT DISTINCT city FROM weather;

-- Latest records for each city
SELECT DISTINCT ON (city) * FROM weather ORDER BY city, last_updated DESC;

-- Average temperature, humidity, wind per city
SELECT city, ROUND(AVG(temp_c),1) AS avg_temp, ROUND(AVG(humidity),1) AS avg_humidity, ROUND(AVG(wind_kph),1) AS avg_wind
FROM weather
GROUP BY city
ORDER BY city;

-- Daily records for a city
SELECT * FROM weather WHERE city = 'Campinas' AND DATE(last_updated) = CURRENT_DATE ORDER BY last_updated DESC;

-- Hottest and coldest city (latest record)
SELECT city, temp_c FROM weather WHERE last_updated = (SELECT MAX(last_updated) FROM weather) ORDER BY temp_c DESC LIMIT 1; -- hottest
SELECT city, temp_c FROM weather WHERE last_updated = (SELECT MAX(last_updated) FROM weather) ORDER BY temp_c ASC LIMIT 1; -- coldest

-- General statistics
SELECT COUNT(*) AS total, MIN(temp_c) AS min_temp, MAX(temp_c) AS max_temp, AVG(temp_c) AS avg_temp FROM weather;

-- Check for duplicate data
SELECT city, last_updated, COUNT(*) FROM weather GROUP BY city, last_updated HAVING COUNT(*) > 1;

-- Index performance
EXPLAIN ANALYZE SELECT * FROM weather WHERE city = 'Campinas' ORDER BY last_updated DESC LIMIT 10; 