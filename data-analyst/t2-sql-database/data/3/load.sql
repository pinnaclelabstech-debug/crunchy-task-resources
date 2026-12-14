-- Loads variant 3: Arogya Diagnostics. Run from the t2-sql-database folder, after schema.sql:
--   psql -d crunchy -f schema.sql -f data/3/load.sql

\copy branches FROM 'data/3/branches.csv' WITH (FORMAT csv, HEADER true)
\copy staff FROM 'data/3/staff.csv' WITH (FORMAT csv, HEADER true)
\copy services FROM 'data/3/services.csv' WITH (FORMAT csv, HEADER true)
\copy customers FROM 'data/3/customers.csv' WITH (FORMAT csv, HEADER true)
\copy bookings FROM 'data/3/bookings.csv' WITH (FORMAT csv, HEADER true)
\copy payments FROM 'data/3/payments.csv' WITH (FORMAT csv, HEADER true)

ANALYZE;
SELECT 'Arogya Diagnostics' AS loaded, (SELECT count(*) FROM bookings) AS bookings, (SELECT count(*) FROM payments) AS payments;
