-- Loads variant 7: Maa-er Ranna Tiffins. Run from the t2-sql-database folder, after schema.sql:
--   psql -d crunchy -f schema.sql -f data/7/load.sql

\copy branches FROM 'data/7/branches.csv' WITH (FORMAT csv, HEADER true)
\copy staff FROM 'data/7/staff.csv' WITH (FORMAT csv, HEADER true)
\copy services FROM 'data/7/services.csv' WITH (FORMAT csv, HEADER true)
\copy customers FROM 'data/7/customers.csv' WITH (FORMAT csv, HEADER true)
\copy bookings FROM 'data/7/bookings.csv' WITH (FORMAT csv, HEADER true)
\copy payments FROM 'data/7/payments.csv' WITH (FORMAT csv, HEADER true)

ANALYZE;
SELECT 'Maa-er Ranna Tiffins' AS loaded, (SELECT count(*) FROM bookings) AS bookings, (SELECT count(*) FROM payments) AS payments;
