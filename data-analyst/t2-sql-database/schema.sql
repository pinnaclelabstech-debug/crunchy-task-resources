-- Crunchy Code · Data Analyst T2 · the 6-table schema.
-- Same tables for every variant; the data (and so every answer) differs by digit.
--
--   createdb crunchy
--   psql -d crunchy -f schema.sql -f data/<your digit>/load.sql
--
-- Re-running this file drops and recreates everything.
-- There are deliberately no indexes beyond the primary keys. Adding the right one is part of the task.

DROP TABLE IF EXISTS payments, bookings, customers, services, staff, branches CASCADE;

CREATE TABLE branches (
    branch_id   integer PRIMARY KEY,
    name        text    NOT NULL,
    city        text    NOT NULL,
    opened_on   date    NOT NULL
);

CREATE TABLE staff (
    staff_id    integer PRIMARY KEY,
    full_name   text    NOT NULL,
    branch_id   integer NOT NULL REFERENCES branches,
    role        text    NOT NULL,          -- Manager | Senior associate | Associate
    joined_on   date    NOT NULL
);

CREATE TABLE services (
    service_id  integer PRIMARY KEY,
    name        text    NOT NULL,
    category    text    NOT NULL,
    list_price  numeric(10,2) NOT NULL
);

CREATE TABLE customers (
    customer_id     integer PRIMARY KEY,
    full_name       text    NOT NULL,
    city            text    NOT NULL,
    segment         text    NOT NULL,      -- Student | Individual | Family | Business
    registered_on   date    NOT NULL,
    home_branch_id  integer NOT NULL REFERENCES branches
);

CREATE TABLE bookings (
    booking_id    integer PRIMARY KEY,
    customer_id   integer NOT NULL REFERENCES customers,
    branch_id     integer NOT NULL REFERENCES branches,
    staff_id      integer NOT NULL REFERENCES staff,
    service_id    integer NOT NULL REFERENCES services,
    booked_at     timestamp NOT NULL,
    status        text    NOT NULL,        -- completed | cancelled | no_show
    quoted_price  numeric(10,2) NOT NULL   -- what the customer was asked to pay
);

CREATE TABLE payments (
    payment_id  integer PRIMARY KEY,
    booking_id  integer NOT NULL REFERENCES bookings,
    paid_at     timestamp NOT NULL,
    amount      numeric(10,2) NOT NULL,    -- always positive
    method      text    NOT NULL,          -- UPI | Cash | Card | Bank transfer
    kind        text    NOT NULL           -- payment | refund
);
