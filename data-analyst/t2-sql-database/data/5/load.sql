-- Loads variant 5: Chalo Rentals. Run from the t2-sql-database folder, after schema.sql:
--   psql -d crunchy -f schema.sql -f data/5/load.sql

\copy branches FROM 'data/5/branches.csv' WITH (FORMAT csv, HEADER true)
\copy staff FROM 'data/5/staff.csv' WITH (FORMAT csv, HEADER true)
\copy services FROM 'data/5/services.csv' WITH (FORMAT csv, HEADER true)
\copy customers FROM 'data/5/customers.csv' WITH (FORMAT csv, HEADER true)
\copy bookings FROM 'data/5/bookings.csv' WITH (FORMAT csv, HEADER true)
\copy payments FROM 'data/5/payments.csv' WITH (FORMAT csv, HEADER true)

ANALYZE;
SELECT 'Chalo Rentals' AS loaded, (SELECT count(*) FROM bookings) AS bookings, (SELECT count(*) FROM payments) AS payments;
