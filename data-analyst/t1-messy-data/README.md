# Data Analyst T1 — your messy dataset

Use the file whose number is your variant digit (last digit of your enrolment reference). T3 tests a hypothesis on **your cleaned version** of this same file, so keep your cleaning notebook reproducible.

| Digit | File | Business | One row is… |
|---|---|---|---|
| 0 | `messy_0_canteen.csv` | Canteen chain | one meal token |
| 1 | `messy_1_library.csv` | Library network | one book issue |
| 2 | `messy_2_gym.csv` | Gym chain | one membership sign-up |
| 3 | `messy_3_clinic.csv` | Diagnostic lab chain | one test booking |
| 4 | `messy_4_tuition.csv` | Tuition centres | one student admission |
| 5 | `messy_5_bike_rental.csv` | Bike and scooter rental | one rental |
| 6 | `messy_6_print_shop.csv` | Print shops | one print order |
| 7 | `messy_7_tiffin.csv` | Tiffin service | one monthly subscription |
| 8 | `messy_8_coworking.csv` | Co-working spaces | one booking |
| 9 | `messy_9_repair.csv` | Repair workshops | one job card |

Every business has branches in five West Bengal cities and covers April 2025 to March 2026.

## What the columns are supposed to be

This is what the owner *says* the columns contain. The file is what the staff actually typed. Your job is to find where the two disagree.

| Column | Should be |
|---|---|
| first column (`token_id`, `issue_id`, …) | The record's ID. Unique per record. |
| date column (`date`, `sample_date`, …) | The day of the transaction. |
| `branch_city` | One of: Kolkata, Howrah, Siliguri, Durgapur, Asansol |
| money columns (`amount`, `fee_paid`, `price`, `charge`, `estimate`, `final_bill`, …) | Rupees |
| counts and measures (`items`, `pages`, `hours`, `km`, `days_borrowed`, …) | Non-negative numbers |
| ages (`member_age`, `patient_age`, `age`) | Years |
| `*_pct` | 0–100 |
| `payment_mode` | UPI, Cash or Card |
| `rating` | Customer rating, 1–5, where collected |
| everything else | A category. Look at `value_counts()` to see the real set. |

## Ground rules

- Don't edit the CSV by hand. Every change happens in your notebook, so it can be re-run.
- The raw file goes in your repo unchanged, under `data/raw/`. Your cleaned file goes in `data/clean/`.
- Some extreme values are mistakes and some are real. A few rows are entered twice, and not always identically. Deciding which is which, and writing down why, is the task.
