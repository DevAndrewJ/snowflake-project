-- Clear the table if running multiple times (optional, uncomment if desired)
-- TRUNCATE TABLE Sales RESTART IDENTITY;

-- Insert 50 random rows into Sales table using generate_series
INSERT INTO Sales (customer_name, product, amount, Sale_date)
SELECT 
    'Customer ' || gs AS customer_name,
    (ARRAY['Laptop', 'Monitor', 'Keyboard', 'Mouse', 'Desk', 'Chair', 'Headphones'])[floor(random() * 7 + 1)] AS product,
    round((random() * 990 + 10)::numeric, 2) AS amount,
    current_date - (random() * 365)::integer AS Sale_date
FROM generate_series(1, 50) as gs;
