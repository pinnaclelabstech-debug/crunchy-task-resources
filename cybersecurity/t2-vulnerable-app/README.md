# Cybersecurity T2 — LedgerLite, the provided vulnerable app

LedgerLite is a small invoicing app for a fictional trading firm. It has **at least five intentional vulnerabilities**, one in each class the card lists: SQL injection, XSS, IDOR, SSRF and broken authentication. Your job: exploit each one, fix it in `app.py`, and show the exploit fails after the fix.

## ⚠️ Lab only

This app is unsafe by design. Run it **only** on the Docker VM inside the host-only network you built in Task 1. Never run it on your laptop's normal network, a college or café network, or a cloud server. Running it anywhere reachable by other people breaks the programme's rules, not just this task's.

## Run it

On your lab's Docker VM:

```bash
docker compose up --build        # http://<docker-vm-ip>:5000
```

No Docker? `pip install flask` and `python app.py` on the same VM works too.

To reset everything (users, invoices, notes), restart the container. The database is rebuilt on every start.

## Accounts

| Username | Password | Role |
|---|---|---|
| `meera` | `meera@2026` | staff |
| `tanvir` | `tanvir@2026` | staff |

Treat Meera as "you": a normal staff user. There is also an admin account; finding a way to act as admin without being told its password is part of the task.

## What to hand in (from the card)

For each vulnerability: reproduction steps, proof of concept, business impact, a CVSS v3.1 score with its vector string, the code fix as a diff, and a re-run of the original exploit that now fails. Fix at the right layer. The card's "watch out" section lists the two most common wrong fixes.

Use Burp Suite for at least two of the five, and document how you used it.
