# Data Analyst T2 — the database and the ten questions

## Load your copy

You need PostgreSQL 16 and `psql` (or DBeaver). From this folder:

```bash
createdb crunchy
psql -d crunchy -f schema.sql -f data/<your digit>/load.sql
```

The last line prints your business name and row counts. Your digit is the last digit of your enrolment reference. Each digit is a different business with different data, so your answers won't match anyone else's.

Windows: run the same commands from "SQL Shell (psql)" after `cd` into this folder, or use DBeaver's "Execute SQL script" on `schema.sql`, then import each CSV from `data/<digit>/` in the order branches, staff, services, customers, bookings, payments.

## The schema

```mermaid
erDiagram
    branches ||--o{ staff : employs
    branches ||--o{ customers : "home branch of"
    branches ||--o{ bookings : takes
    customers ||--o{ bookings : makes
    staff ||--o{ bookings : handles
    services ||--o{ bookings : "is booked as"
    bookings ||--o{ payments : "is paid by"
```

| Table | One row is… | Watch for |
|---|---|---|
| `branches` | a branch | |
| `staff` | an employee, at one branch | |
| `services` | something the business sells, with a list price | |
| `customers` | a registered customer, with a home branch and a segment | Some customers have never booked anything. |
| `bookings` | one booking: who, where, which staff member, which service, when, the outcome (`completed`, `cancelled`, `no_show`) and `quoted_price` | A customer can book at a branch that isn't their home branch. |
| `payments` | money moving for a booking. `kind` is `payment` (money in) or `refund` (money out). `amount` is always positive. | A booking can have **zero**, one or several payment rows. |

## Definitions (use these exactly)

- **Net revenue** = sum of `amount` where `kind = 'payment'` **minus** sum of `amount` where `kind = 'refund'`. It counts every booking status, because a no-show's deposit is still money in.
- **When** revenue happened = the booking's `booked_at`, not the payment date.
- **Fully paid** = a completed booking whose net payments are at least its `quoted_price`.

## The ten questions

One query per question. Every answer comes from SQL, not from pandas.

1. **Branch scoreboard.** For each branch: the number of completed bookings, and net revenue. Highest revenue first.
2. **What sells.** The top 5 services by net revenue, and each one's share (%) of the business's total net revenue.
3. **Signed up, never came.** For each home branch: how many registered customers have never made a single booking, and what percentage of that branch's customers that is.
4. **Money still owed.** How many *completed* bookings are not fully paid, how much is outstanding in total (quoted price − net paid), and the 10 bookings with the most outstanding.
5. **Staff leaderboard.** In each branch, the top 2 staff members by net revenue from the bookings they handled. If two people tie, show both.
6. **Month on month.** Net revenue for each month of 2025, with the change from the previous month in rupees and in %.
7. **Running total.** For each branch, its cumulative net revenue at the end of every month of 2025.
8. **Coming back.** For customers with at least two *completed* bookings: the average number of days between their first and second completed booking, by customer segment.
9. **Lost bookings.** For each service category: the cancellation rate, the no-show rate and the two combined. Which category loses the most bookings?
10. **Each branch's best seller.** For each branch, the single service that brought in the most net revenue. If two services tie, show both.

## The optimisation (one query)

Pick your slowest query and run `EXPLAIN ANALYZE` on it. Save the plan, add an index or rewrite the query, then run `EXPLAIN ANALYZE` again. Put both plans and both execution times in QUERIES.md.

The schema ships with **no indexes except primary keys**. Look at which columns your joins use.

## Hints that are not answers

- Q3 and Q4 are the two where an `INNER JOIN` quietly gives a wrong number. Work out why before you write them.
- Q5 and Q10 say "if two tie, show both". That decides which ranking function you use.
- Q7: a `WHERE` clause runs before a window function. Think about what that does to a running total.
