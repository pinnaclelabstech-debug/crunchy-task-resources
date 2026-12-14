# Python Backend T1 — the module you're handed

`sales_report.py` is the monthly sales report for a small shop. It runs and it prints numbers. Some of them are wrong.

## What's here

| Path | What it is |
|---|---|
| `sales_report.py` | The module. About 340 lines, no type hints. It holds the same timing and logging code, copy-pasted into nine functions, and it reads whole files into memory. |
| `tests/test_sales_report.py` | The provided test suite. **Two tests fail on purpose** as handed to you. |
| `data/orders_sample.csv` | 12 hand-checkable rows the tests use. |
| `data/orders_march.csv` | What the shop counter actually produced in March. Run the report on this. |
| `tools/make_big_orders.py` | Makes a 1,000,000-row file for your tracemalloc measurement. |

## Start

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest                                                 # 2 failures expected
python sales_report.py data/orders_march.csv 2026-03-01 2026-03-31 report.csv
```

## The rules for this task

- **There are four bugs.** The two failing tests point at two of them. The other two are not covered by any test. Read the code and run it on `orders_march.csv`, then compare what you see with the file itself.
- Every test in `tests/test_sales_report.py` must pass at the end, **unchanged**. Add your own tests in a new file. You'll want at least one for each of the two uncovered bugs.
- Fix first, then refactor. Keep the suite green after every commit.
- Do not rewrite it from scratch. Repairing existing code is the skill being tested.
- The CLI and the function names must still work the same way when you're done. Someone else's script imports this module.

## For the memory measurement

```bash
python tools/make_big_orders.py 1000000 data/orders_big.csv
```

Use `tracemalloc` to record peak memory for the same report, before and after your generator change. Put both numbers in your README. Add `data/orders_big.csv` to `.gitignore`.
