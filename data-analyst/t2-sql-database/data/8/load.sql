-- Loads variant 8: Desk & Co Workspaces. Run from the t2-sql-database folder, after schema.sql:
--   psql -d crunchy -f schema.sql -f data/8/load.sql

\copy branches FROM 'data/8/branches.csv' WITH (FORMAT csv, HEADER true)
\copy staff FROM 'data/8/staff.csv' WITH (FORMAT csv, HEADER true)
\copy services FROM 'data/8/services.csv' WITH (FORMAT csv, HEADER true)
\copy customers FROM 'data/8/customers.csv' WITH (FORMAT csv, HEADER true)
\copy bookings FROM 'data/8/bookings.csv' WITH (FORMAT csv, HEADER true)
\copy payments FROM 'data/8/payments.csv' WITH (FORMAT csv, HEADER true)

ANALYZE;
SELECT 'Desk & Co Workspaces' AS loaded, (SELECT count(*) FROM bookings) AS bookings, (SELECT count(*) FROM payments) AS payments;
