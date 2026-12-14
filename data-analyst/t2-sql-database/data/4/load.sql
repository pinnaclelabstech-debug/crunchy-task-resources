-- Loads variant 4: Pathshala Tuition. Run from the t2-sql-database folder, after schema.sql:
--   psql -d crunchy -f schema.sql -f data/4/load.sql

\copy branches FROM 'data/4/branches.csv' WITH (FORMAT csv, HEADER true)
\copy staff FROM 'data/4/staff.csv' WITH (FORMAT csv, HEADER true)
\copy services FROM 'data/4/services.csv' WITH (FORMAT csv, HEADER true)
\copy customers FROM 'data/4/customers.csv' WITH (FORMAT csv, HEADER true)
\copy bookings FROM 'data/4/bookings.csv' WITH (FORMAT csv, HEADER true)
\copy payments FROM 'data/4/payments.csv' WITH (FORMAT csv, HEADER true)

ANALYZE;
SELECT 'Pathshala Tuition' AS loaded, (SELECT count(*) FROM bookings) AS bookings, (SELECT count(*) FROM payments) AS payments;
