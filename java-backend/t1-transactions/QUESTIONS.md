# Java Backend T1 — the dataset and the six questions

## Get your data

You need Java 21. From this folder:

```bash
java GenerateTransactions.java <your digit>          # 200,000 rows -> transactions-<digit>.csv
java GenerateTransactions.java <your digit> 20000    # 20,000 rows  -> transactions-<digit>-20k.csv
```

Your digit is the last digit of your enrolment reference (see `00-start-here/VARIANTS.md`). The files are about 15 MB and 1.5 MB. You don't have to commit the big one: the card allows "a download script". Commit a `scripts/get-data.sh` (or `.bat`) that runs the generator instead.

`sample-transactions.csv` (1,000 rows, variant 0) is only there so you can look at the shape before generating your own.

## Columns

| Column | Type | Notes |
|---|---|---|
| `txn_id` | text | Unique per row, e.g. `T3100457` |
| `timestamp` | `yyyy-MM-ddTHH:mm:ss` | All of 2025, sorted ascending |
| `customer_id` | text | `C00001` … |
| `city` | text | One of 8 West Bengal cities |
| `category` | text | What was bought; depends on your domain |
| `payment_method` | text | `UPI`, `CARD`, `CASH`, `WALLET` |
| `amount` | decimal | Rupees, 2 decimals |
| `status` | text | `SUCCESS`, `REFUNDED`, `FAILED` |

**Money is only earned on `SUCCESS` rows.** Every question below that says "spend" or "revenue" means SUCCESS rows only.

## The six questions

Answer each one twice: once with loops, once with Streams. Both versions must print the same answer.

**Q1. Top customers.** The 10 customers with the highest total spend. For each: customer id, total spend, number of SUCCESS transactions. Highest first; ties broken by customer id.

**Q2. Monthly totals.** For each month of 2025, January to December: total revenue and number of SUCCESS transactions. Months in calendar order.

**Q3. Duplicates.** A payment terminal sometimes records the same payment twice. A duplicate is a row with the same `customer_id`, `timestamp`, `amount`, `category` and `status` as an earlier row, but a different `txn_id`. Report:
- how many duplicate groups there are, and how many extra rows they add;
- the first 10 groups by timestamp, with all their `txn_id`s.

**Q4. Anomalies.** Take customers with at least 5 SUCCESS transactions. An anomaly is one of their SUCCESS transactions whose amount is **more than 10 times that customer's median** SUCCESS amount. Report how many there are, and the 10 with the highest ratio (txn id, customer, amount, median, ratio).

**Q5. Category report.** For each category: revenue, number of SUCCESS transactions and average transaction value. Highest revenue first.

**Q6. Refund rate by city.** For each city: refund rate = REFUNDED ÷ (SUCCESS + REFUNDED), as a percentage to 2 decimal places. Highest first. Then one line: which `payment_method` has the highest share of FAILED transactions?

## What goes in FINDINGS.md

- Your six answers (at 200k rows).
- A timings table: each question × {loops, Streams} × {20k, 200k}. Time the query, not the CSV parsing, and warm the JVM up first (run each version a few times and time a later run).
- One line per question naming the collection you chose (HashMap, TreeMap, List…) and why.
- Where Streams made the code harder to read, not easier. Be specific: name the question.

Q3 and Q4 are where most people get a different answer the first time. Check your rules against the definitions above before you trust your output.
