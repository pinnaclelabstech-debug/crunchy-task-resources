"""The model you are handed. Do not change this file; build your own beside it.

    python given_model.py <your digit>

It trains the team's current model and prints the number they were proud of.
"""
import sys

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

DIGIT = sys.argv[1] if len(sys.argv) > 1 else "0"
FILES = {
    "0": (
        "0_canteen_token_misuse.csv",
        "token_misuse"
    ),
    "1": (
        "1_library_book_lost.csv",
        "book_lost"
    ),
    "2": (
        "2_gym_injury_reported.csv",
        "injury_reported"
    ),
    "3": (
        "3_clinic_sample_rejected.csv",
        "sample_rejected"
    ),
    "4": (
        "4_tuition_fee_default.csv",
        "fee_default"
    ),
    "5": (
        "5_bike_rental_major_damage.csv",
        "major_damage"
    ),
    "6": (
        "6_print_shop_order_disputed.csv",
        "order_disputed"
    ),
    "7": (
        "7_tiffin_complaint_escalated.csv",
        "complaint_escalated"
    ),
    "8": (
        "8_coworking_payment_default.csv",
        "payment_default"
    ),
    "9": (
        "9_repair_repair_failed.csv",
        "repair_failed"
    )
}

path, target = FILES[DIGIT]
df = pd.read_csv(path)
X = df[["account_age_days", "transactions_last_90d", "avg_ticket_rupees",
        "late_or_missed_last_90d", "support_contacts_last_90d", "distance_km"]]
y = df[target]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

model = LogisticRegression(max_iter=60)
model.fit(X_train, y_train)
pred = model.predict(X_test)

out = df.loc[X_test.index, ["record_id", "city_tier", "channel", "age_band", target]].copy()
out["predicted"] = pred
out["predicted_probability"] = model.predict_proba(X_test)[:, 1].round(4)
out.to_csv(f"given_predictions_{DIGIT}.csv", index=False)

print(f"Model report — {target}")
print(f"  Test rows:  {len(y_test)}")
print(f"  Accuracy:   {accuracy_score(y_test, pred):.1%}")
print("  Status:     ready to deploy")
