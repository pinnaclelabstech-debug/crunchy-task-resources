# Your variant digit and domain

Every Crunchy Code student builds the same skills on a slightly different project. Your **variant digit** decides which one. It keeps your work yours: two students in the same batch never hand in the same app.

## 1. Find your digit

Your variant digit is the **last digit of your enrolment reference**. The reference is on your dashboard (Profile) and on your offer letter.

| Enrolment reference | Variant digit |
|---|---|
| CC/2026/DECP1/00**3** | 3 |
| CC/2026/NOV/01**0** | 0 |
| CC/2026/AUG/02**7** | 7 |

Your digit never changes, even if you switch programme. Write it in the README of every repo you submit, like this:

```
Variant digit: 3 · Domain: Clinic / diagnostic lab
```

## 2. Find your domain (Java, Python, Frontend, Full Stack)

These programmes use your digit to pick the **business you are building for**. Wherever a task says "your seeded domain", it means this.

| Digit | Domain | The paper register they want to replace | Fields to start from |
|---|---|---|---|
| 0 | Canteen / mess | Daily meal-token book | token no, student/member, meal (breakfast/lunch/dinner), date, price, paid? |
| 1 | Library | Book issue register | book id, title, author, member, issue date, due date, returned? |
| 2 | Gym / fitness studio | Membership and attendance register | member id, name, plan (monthly/quarterly/annual), start date, end date, check-ins |
| 3 | Clinic / diagnostic lab | Test booking register | booking id, patient name, test (CBC, lipid profile…), sample date, report status, amount |
| 4 | Tuition centre | Student fee and attendance register | student id, name, class, subject batch, monthly fee, paid month, attendance |
| 5 | Bike or scooter rental | Rental log | rental id, vehicle no, customer, start time, end time, km, charge, deposit |
| 6 | Print shop | Order book | order id, customer, pages, colour/B&W, binding, due time, price, status |
| 7 | Tiffin delivery | Subscription and delivery sheet | customer, address area, plan (veg/non-veg, lunch/dinner), start date, days delivered, dues |
| 8 | Co-working space | Desk booking register | booking id, member, desk/cabin, date, slot (half/full day), price, paid? |
| 9 | Repair workshop | Job card book | job id, customer, item (phone/laptop/appliance), fault, estimate, status, delivered date |

The fields are a starting point, not a rule. Add what your app needs. A reader should be able to tell your domain from your class names, table names and screens without opening the README.

## 3. Data, AI and Cybersecurity: your digit picks a dataset or a lab

| Programme | What the digit selects | Where |
|---|---|---|
| Data Analyst T1–T3 | Your messy dataset (domain-themed, same table above) | `data-analyst/t1-messy-data/` |
| Data Analyst T2 | Your copy of the 6-table database | `data-analyst/t2-sql-database/data/<digit>/` |
| Data Scientist T1 | Your prediction dataset | `data-scientist/t1-datasets/` |
| Data Scientist T2 | Your copy of the "95% accurate" model | `data-scientist/t2-misleading-model/` |
| AI Engineer T1 | The dataset you train your hand-built network on | `ai-engineer/DATASETS.md` |
| AI Engineer T2 | The image dataset for your CNN | `ai-engineer/DATASETS.md` |
| Cybersecurity T1 | Your lab target profile | `cybersecurity/t1-lab-profiles.md` |
| Cybersecurity T4 | Your engagement target | `cybersecurity/t4-engagement-lab.md` |

Java Backend T1 also uses your digit: it is the seed for your transaction file, so your answers are different from everyone else's.

## 4. Questions

If something on a task card mentions a file, list or dataset that you cannot find in this pack, tell us. Write to us with your enrolment reference, programme and task number. That is a gap on our side, not yours.
