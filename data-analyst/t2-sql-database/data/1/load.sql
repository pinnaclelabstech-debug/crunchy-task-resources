-- Loads variant 1: Boipara Libraries. Run from the t2-sql-database folder, after schema.sql:
--   psql -d crunchy -f schema.sql -f data/1/load.sql

\copy branches FROM 'data/1/branches.csv' WITH (FORMAT csv, HEADER true)
\copy staff FROM 'data/1/staff.csv' WITH (FORMAT csv, HEADER true)
\copy services FROM 'data/1/services.csv' WITH (FORMAT csv, HEADER true)
\copy customers FROM 'data/1/customers.csv' WITH (FORMAT csv, HEADER true)
\copy bookings FROM 'data/1/bookings.csv' WITH (FORMAT csv, HEADER true)
\copy payments FROM 'data/1/payments.csv' WITH (FORMAT csv, HEADER true)

ANALYZE;
SELECT 'Boipara Libraries' AS loaded, (SELECT count(*) FROM bookings) AS bookings, (SELECT count(*) FROM payments) AS payments;
