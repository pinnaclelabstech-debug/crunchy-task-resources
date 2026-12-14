-- Loads variant 9: FixIt Workshop. Run from the t2-sql-database folder, after schema.sql:
--   psql -d crunchy -f schema.sql -f data/9/load.sql

\copy branches FROM 'data/9/branches.csv' WITH (FORMAT csv, HEADER true)
\copy staff FROM 'data/9/staff.csv' WITH (FORMAT csv, HEADER true)
\copy services FROM 'data/9/services.csv' WITH (FORMAT csv, HEADER true)
\copy customers FROM 'data/9/customers.csv' WITH (FORMAT csv, HEADER true)
\copy bookings FROM 'data/9/bookings.csv' WITH (FORMAT csv, HEADER true)
\copy payments FROM 'data/9/payments.csv' WITH (FORMAT csv, HEADER true)

ANALYZE;
SELECT 'FixIt Workshop' AS loaded, (SELECT count(*) FROM bookings) AS bookings, (SELECT count(*) FROM payments) AS payments;
