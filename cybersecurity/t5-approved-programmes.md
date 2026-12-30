# Cybersecurity T5 — two routes, one report

The task is scope discipline, method and a report somebody would accept. You can show all three without touching a real company. **Both routes count the same.** Unless you have a strong reason, take the practice route.

## Route 1: practice (start today, needs nobody)

- **Target:** OWASP crAPI, a deliberately vulnerable web and API application: `github.com/OWASP/crAPI`, Docker instructions in its README. If your machine is short of memory, use OWASP Juice Shop instead, unless it was your T1 target.
- **Where it runs:** in a VM on your host-only network, exactly as in T1. Never on a public address.
- **The rules you follow:** choose a real public programme that passes the checklist below, and read its policy. You will not test that company. You will test crAPI **as if that policy applied to it**: the same out-of-scope techniques, the same limits on automation, the same rules on data.
- **What you hand in:** everything on the card. The policy summary is of the real programme. The activity log and the report are about crAPI, written in the real programme's template.

## Route 2: a real programme (only after our written OK)

A programme can be used only when **every** box is ticked:

- [ ] It is a **public** bug bounty or vulnerability disclosure programme (VDP) on HackerOne, Bugcrowd, Intigriti or YesWeHack, or a VDP published on the organisation's own site (often at `/.well-known/security.txt` or a "Responsible disclosure" page).
- [ ] Its policy has a **safe harbour** clause: it says plainly that good-faith research within scope won't lead to legal action.
- [ ] Its scope lists the assets you may test **by name** (domains, apps, APIs).
- [ ] It does not require you to be over 18, a resident of another country, or under an NDA (private programmes are out).
- [ ] It doesn't forbid the testing you plan. Many forbid automated scanning entirely.
- [ ] It isn't a bank, hospital, government service, payment processor, telecom operator or anything else where a mistake could hurt real people. Choose something where the worst case is an annoyed engineer.

Good places to start: the HackerOne and Bugcrowd public programme directories (filter for programmes accepting new researchers), and the "Responsible disclosure" pages of software companies you already use.

Then:

1. Read three policies before you choose. Write down how they differ. That comparison goes in your policy summary.
2. Reply to your Task 5 email with the programme link, your policy summary (in-scope and out-of-scope assets listed explicitly) and your PERSONAL_ROE.md.
3. Wait for a written "OK" from Crunchy Code. **No reply is not a yes.** Send no request to the target before it. While you wait, start route 1. If the OK doesn't come, finish that.
4. When your report is ready, reply to the same email with it and your activity log. Send it to the programme only after a second written OK. A negative-result report is handed in to us only.

Permission from us is not permission from the company. What makes your testing legal is staying inside their published scope and safe harbour, and that is your responsibility.

## Stop immediately if

- you see another user's real personal data, even briefly. Stop, don't keep or share it, note in your log what you saw and when, and write to us the same day;
- a request causes an error that looks like it affected the service for other people;
- you're unsure whether an asset is in scope.

Stopping is always the right call on this task. Nobody has ever been removed from Crunchy Code for stopping too early.
