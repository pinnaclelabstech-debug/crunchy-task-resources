# Cybersecurity T5 — approved programmes and mentor sign-off

## 1. Which programmes are approved

A programme is approved for T5 when **every** box below is ticked, and your mentor has confirmed your pick in writing before you send a single request.

- [ ] It is a **public** bug bounty or vulnerability disclosure programme (VDP) on HackerOne, Bugcrowd, Intigriti or YesWeHack, or a VDP published on the organisation's own site (often at `/.well-known/security.txt` or a "Responsible disclosure" page).
- [ ] Its policy has a **safe harbour** clause: it says plainly that good-faith research within scope won't lead to legal action.
- [ ] Its scope lists the assets you may test **by name** (domains, apps, APIs).
- [ ] It does not require you to be over 18, a resident of another country, or under an NDA (private programmes are out).
- [ ] It doesn't forbid the testing you plan. Many forbid automated scanning entirely.
- [ ] It isn't a bank, hospital, government service, payment processor, telecom operator or anything else where a mistake could hurt real people. Choose something where the worst case is an annoyed engineer.

Good places to start: the HackerOne and Bugcrowd public programme directories (filter for programmes accepting new researchers), and the "Responsible disclosure" pages of software companies you already use.

## 2. Picking

1. Read three policies before you choose. Write down how they differ. That comparison goes in your policy summary.
2. Send your mentor the programme link, your policy summary (in-scope and out-of-scope assets listed explicitly) and your PERSONAL_ROE.md.
3. Wait for a written "approved". Testing starts after that message, and the message goes in your evidence pack.

## 3. Mentor sign-off before you submit

Nothing is submitted to a real programme without sign-off. That includes a negative-result report, which you submit only to us.

1. Finish your report in the programme's own template.
2. Send it to your mentor with your activity log.
3. Your mentor checks four things: the finding is in scope, the reproduction steps work as written, no real user data was accessed or kept, and the severity isn't inflated.
4. You get one of three replies: **submit**, **fix these things first**, or **don't submit** (with the reason). Only "submit" lets you send it.

## 4. Stop immediately if

- you see another user's real personal data, even briefly. Stop, don't keep or share it, note in your log what you saw and when, and tell your mentor the same day;
- a request causes an error that looks like it affected the service for other people;
- you're unsure whether an asset is in scope.

Stopping is always the right call on this programme. Nobody has ever been removed from Crunchy Code for stopping too early.
