-- Database initialization script
-- Creates the weather table to store meteorological data

CREATE TABLE IF NOT EXISTS weather (
    id BIGSERIAL PRIMARY KEY,
    city VARCHAR(100) NOT NULL,
    region VARCHAR(100),
    country VARCHAR(100),
    temp_c DECIMAL(4,1),
    wind_kph DECIMAL(5,1),
    humidity INTEGER,
    last_updated TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes to improve query performance
CREATE INDEX IF NOT EXISTS idx_weather_city ON weather(city);
CREATE INDEX IF NOT EXISTS idx_weather_last_updated ON weather(last_updated);
CREATE INDEX IF NOT EXISTS idx_weather_created_at ON weather(created_at);

-- Table comments
COMMENT ON TABLE weather IS 'Table to store meteorological data collected by the API';
COMMENT ON COLUMN weather.city IS 'City name';
COMMENT ON COLUMN weather.region IS 'Region/State of the city';
COMMENT ON COLUMN weather.country IS 'Country of the city';
COMMENT ON COLUMN weather.temp_c IS 'Temperature in degrees Celsius';
COMMENT ON COLUMN weather.wind_kph IS 'Wind speed in km/h';
COMMENT ON COLUMN weather.humidity IS 'Relative humidity in percentage';
COMMENT ON COLUMN weather.last_updated IS 'Timestamp of the last data update';
COMMENT ON COLUMN weather.created_at IS 'Timestamp when the record was inserted in the database'; 