-- Loads variant 2: IronHouse Gym. Run from the t2-sql-database folder, after schema.sql:
--   psql -d crunchy -f schema.sql -f data/2/load.sql

\copy branches FROM 'data/2/branches.csv' WITH (FORMAT csv, HEADER true)
\copy staff FROM 'data/2/staff.csv' WITH (FORMAT csv, HEADER true)
\copy services FROM 'data/2/services.csv' WITH (FORMAT csv, HEADER true)
\copy customers FROM 'data/2/customers.csv' WITH (FORMAT csv, HEADER true)
\copy bookings FROM 'data/2/bookings.csv' WITH (FORMAT csv, HEADER true)
\copy payments FROM 'data/2/payments.csv' WITH (FORMAT csv, HEADER true)

ANALYZE;
SELECT 'IronHouse Gym' AS loaded, (SELECT count(*) FROM bookings) AS bookings, (SELECT count(*) FROM payments) AS payments;
