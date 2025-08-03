CREATE TABLE IF NOT EXISTS btc_usdt_prices (
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(10),
    price NUMERIC,
    timestamp TIMESTAMP
);