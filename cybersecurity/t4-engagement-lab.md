# Cybersecurity T4 — your engagement target

The card says "a provided lab environment". Yours is a VulnHub virtual machine, mostly from the **DC series by DCAU**: purpose-built vulnerable Linux boxes, each with a privilege-escalation path. Each digit gets a different machine, so no two engagements in a batch are the same.

| Digit | Target VM | Find it at |
|---|---|---|
| 0 | DC: 6 | vulnhub.com/?q=DC-6 |
| 1 | DC: 1 | vulnhub.com/entry/dc-1,292/ |
| 2 | DC: 2 | vulnhub.com/entry/dc-2,311/ |
| 3 | DC: 3 | vulnhub.com/?q=DC-3 |
| 4 | DC: 4 | vulnhub.com/?q=DC-4 |
| 5 | DC: 5 | vulnhub.com/entry/dc-5,314/ |
| 6 | DC: 7 | vulnhub.com/?q=DC-7 |
| 7 | DC: 8 | vulnhub.com/?q=DC-8 |
| 8 | DC: 9 | vulnhub.com/entry/dc-9,412/ |
| 9 | Basic Pentesting: 1 | vulnhub.com/entry/basic-pentesting-1,216/ |

The DC series is at vulnhub.com/series/dc,199/. Digit 9's machine is from a different author but has the same shape: a few services, a web foothold and a privilege-escalation path. Check the file hash on the download page before you import the VM.

## Rules of this engagement

You are the tester. Your "client" is Crunchy Code, and this page is your authorisation. SCOPE.md must still be written and committed **before any activity**, and it must contain:

- **Target:** the single IP your DC VM gets on your host-only network. Nothing else on that network is in scope, including your other lab targets.
- **Permitted techniques:** network and service enumeration, web application testing, password attacks **against this VM only**, exploitation, local privilege escalation.
- **Not permitted:** anything that leaves the host-only network, denial of service, attacking your own host machine, and changing the VM's network settings to reach the internet.
- **Timing window:** the dates you will test, written as a range.
- **Escalation:** if anything suggests the VM is not isolated, shut it down first. Then reply to any Crunchy Code email and say what you saw.
- **Cleanup:** what you will remove before you finish. Every file, user and shell you create goes in the activity log.

## Walkthroughs

Public walkthroughs exist for every DC machine. Reading one before you have worked the machine yourself defeats the task, and your activity log will show it: timestamps, dead ends and the order you tried things in. If you are stuck for more than a day, look up the one technique you are missing, not the machine, and log what you searched for. That is honest. A walkthrough pasted into your report is not.

## Hardware

The DC VMs are small (512 MB–1 GB RAM). Shut down your T1 targets while you run this one if memory is tight.
