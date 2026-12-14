# Full Stack Engineer T2 — the flawed implementation

`server.js` is the auth service of "QuickDesk", a made-up helpdesk app. It looks reasonable: bcrypt, JWTs, refresh tokens, roles. It also has several real flaws, the kind that turn up in production code reviews.

## Run it (on your own machine only)

```bash
npm install
npm start          # http://127.0.0.1:4100
```

It binds to `127.0.0.1` on purpose. Do not expose it on a network, deploy it, or point any tool at anything other than your own copy.

Two seeded accounts exist so you have something to attack:

| Email | Password | Role |
|---|---|---|
| `admin@quickdesk.local` | `Admin@2026` | admin |
| `ravi@quickdesk.local` | `Ravi@2026` | agent |

Pretend you only know Ravi's login. A finding that needs the admin password isn't a finding.

## Endpoints

| Method | Path | Auth | What it does |
|---|---|---|---|
| POST | `/api/register` | none | `{ email, password, name }` → new customer account |
| POST | `/api/login` | none | `{ email, password }` → `{ user, accessToken, refreshToken }` |
| POST | `/api/refresh` | none | `{ refreshToken }` → a new access token |
| POST | `/api/logout` | Bearer | Logs you out |
| GET | `/api/me` | Bearer | Your profile |
| GET | `/api/tickets` | Bearer | Your tickets |
| GET | `/api/admin/users` | Bearer, admin | Every user |

## Your job (from the card)

Find **at least three** vulnerabilities with Postman or curl. For each, write in AUDIT.md:

1. what's wrong, with the line in `server.js`;
2. the exact steps to reproduce it (requests and responses);
3. the impact, in plain words: who can do what to whom;
4. the fix, as a code change.

The card's approach section lists the classes of attack to try. There are more than three flaws here; three well-documented ones beat six vague ones. Then turn the same attacks on your own auth system and write SELF_AUDIT.md.
