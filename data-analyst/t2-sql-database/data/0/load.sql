-- Loads variant 0: Annapurna Canteens. Run from the t2-sql-database folder, after schema.sql:
--   psql -d crunchy -f schema.sql -f data/0/load.sql

\copy branches FROM 'data/0/branches.csv' WITH (FORMAT csv, HEADER true)
\copy staff FROM 'data/0/staff.csv' WITH (FORMAT csv, HEADER true)
\copy services FROM 'data/0/services.csv' WITH (FORMAT csv, HEADER true)
\copy customers FROM 'data/0/customers.csv' WITH (FORMAT csv, HEADER true)
\copy bookings FROM 'data/0/bookings.csv' WITH (FORMAT csv, HEADER true)
\copy payments FROM 'data/0/payments.csv' WITH (FORMAT csv, HEADER true)

ANALYZE;
SELECT 'Annapurna Canteens' AS loaded, (SELECT count(*) FROM bookings) AS bookings, (SELECT count(*) FROM payments) AS payments;
