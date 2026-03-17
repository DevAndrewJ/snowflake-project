CREATE TABLE IF NOT EXISTS Sales (
    Id SERIAL PRIMARY KEY,
    customer_name TEXT NOT NULL,
    product TEXT NOT NULL,
    amount NUMERIC,
    Sale_date DATE
);
