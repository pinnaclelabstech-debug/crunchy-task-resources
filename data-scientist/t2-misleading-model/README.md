# Data Scientist T2 — the model you're handed

Your team's model reports high accuracy and the status "ready to deploy". Your job is to find out whether it should be deployed.

## Run it

```bash
pip install pandas scikit-learn
python given_model.py <your digit>
```

It prints the team's report and writes `given_predictions_<digit>.csv` (the test rows, with predictions and probabilities). Don't edit `given_model.py`. Build your own notebook beside it and use the **same split** (`test_size=0.25, random_state=42`) so your numbers can be compared with the original.

## Your file

| Digit | File | Event (target = 1 when…) |
|---|---|---|
| 0 | `0_canteen_token_misuse.csv` | the meal token was used by someone other than the member (caught at a spot check) |
| 1 | `1_library_book_lost.csv` | the book was never returned and was written off |
| 2 | `2_gym_injury_reported.csv` | the member reported an injury on the premises |
| 3 | `3_clinic_sample_rejected.csv` | the sample was rejected by the lab and had to be collected again |
| 4 | `4_tuition_fee_default.csv` | the student left without paying dues of more than one month |
| 5 | `5_bike_rental_major_damage.csv` | the vehicle needed repairs costing more than the deposit |
| 6 | `6_print_shop_order_disputed.csv` | the customer disputed the bill and refused to pay in full |
| 7 | `7_tiffin_complaint_escalated.csv` | a food-quality complaint was escalated to the owner |
| 8 | `8_coworking_payment_default.csv` | the member's payment was more than 30 days overdue |
| 9 | `9_repair_repair_failed.csv` | the device was returned to the customer unrepaired |

## Columns

| Column | Meaning |
|---|---|
| `record_id` | Row ID |
| `city_tier` | Tier 1, 2 or 3 city: use it for your slice analysis |
| `channel` | How the customer usually deals with the business: App, Walk-in or Phone |
| `age_band` | Customer age band |
| `account_age_days` | Days since the customer's first transaction |
| `transactions_last_90d` | Transactions in the last 90 days |
| `avg_ticket_rupees` | Average transaction value |
| `late_or_missed_last_90d` | Late, missed or bounced items in the last 90 days |
| `support_contacts_last_90d` | Calls, chats or counter complaints in the last 90 days |
| `distance_km` | Distance from the nearest branch |
| last column | TARGET: 1 when the event happened |

The slice columns (`city_tier`, `channel`, `age_band`) are not used by the given model. You can decide whether yours should use them, but MODEL_RISK.md has to say why.
