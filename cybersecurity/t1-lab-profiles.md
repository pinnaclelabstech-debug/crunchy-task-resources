# Cybersecurity T1 — your lab target profile

Your variant digit picks the two vulnerable targets in your lab. Your digit is the last digit of your enrolment reference.

| Digit | Profile | Target 1 | Target 2 |
|---|---|---|---|
| 0, 5 | A | Metasploitable 2 (VM) | DVWA (Docker) |
| 1, 6 | B | Metasploitable 2 (VM) | OWASP Juice Shop (Docker) |
| 2, 7 | C | Metasploitable 2 (VM) | OWASP Mutillidae II (Docker) |
| 3, 8 | D | DVWA (Docker) | OWASP Juice Shop (Docker) |
| 4, 9 | E | DVWA (Docker) | OWASP Mutillidae II (Docker) |

## Where to get them (official sources only)

| Target | Get it from | Notes |
|---|---|---|
| Kali Linux | kali.org → Get Kali → Virtual Machines | Your attacker box |
| Metasploitable 2 | Rapid7's download page, or its SourceForge project page | Ancient Ubuntu, full of holes. **Never** give it a network adapter that reaches your LAN or the internet. |
| DVWA | github.com/digininja/DVWA (Docker instructions in its README) | Set the security level in the app |
| OWASP Juice Shop | owasp.org/www-project-juice-shop → Docker image `bkimminich/juice-shop` | Runs on port 3000 |
| OWASP Mutillidae II | github.com/webpwnized/mutillidae-dockerhub → `docker compose up -d` | Click "setup/reset the DB" on first load |

The Docker targets run inside **one Linux VM** (Ubuntu Server or Debian with Docker installed) that sits on your host-only network. They do not run on your laptop's own Docker. That keeps them behind the same isolation boundary as everything else.

## Lab layout everyone builds

```
               ┌──────────────── Host-only network (e.g. 192.168.56.0/24) ────────────────┐
               │                                                                          │
   Kali VM  ───┤        Target VM 1                       Target VM 2 (Docker host)       │
 192.168.56.10 │     192.168.56.20                        192.168.56.30                   │
               └──────────────────────────────────────────────────────────────────────────┘
        NO NAT adapter on the targets · NO bridged adapter on anything · Kali may have NAT only while you install tools, then remove it
```

## Isolation proof for your README

From each target, run `ping -c 3 8.8.8.8` and `ping -c 3 <your router's IP>`. Both must fail. Screenshot both. Then run `ip route` on each target and screenshot that too.

## Hardware

8 GB RAM is the minimum (Kali 2 GB, Metasploitable 512 MB, Docker VM 2 GB). With 16 GB you won't have to think about it. If your laptop can't hold three VMs, use profile D or E. Both targets run in one Docker VM, so you need only two VMs in total.

The Task 2 practice app (`t2-vulnerable-app/`) and your Task 4 target will join the same host-only network later, so leave room on it.
