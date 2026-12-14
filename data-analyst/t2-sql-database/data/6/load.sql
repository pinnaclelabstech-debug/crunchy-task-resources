-- Loads variant 6: Chhapa Print Hub. Run from the t2-sql-database folder, after schema.sql:
--   psql -d crunchy -f schema.sql -f data/6/load.sql

\copy branches FROM 'data/6/branches.csv' WITH (FORMAT csv, HEADER true)
\copy staff FROM 'data/6/staff.csv' WITH (FORMAT csv, HEADER true)
\copy services FROM 'data/6/services.csv' WITH (FORMAT csv, HEADER true)
\copy customers FROM 'data/6/customers.csv' WITH (FORMAT csv, HEADER true)
\copy bookings FROM 'data/6/bookings.csv' WITH (FORMAT csv, HEADER true)
\copy payments FROM 'data/6/payments.csv' WITH (FORMAT csv, HEADER true)

ANALYZE;
SELECT 'Chhapa Print Hub' AS loaded, (SELECT count(*) FROM bookings) AS bookings, (SELECT count(*) FROM payments) AS payments;
