# Cybersecurity T3 — the provided material

The card's "provided" items: three bad implementations to break, and a repository to review.

| Folder | Card item | What's inside | What you do |
|---|---|---|---|
| `1-ecb-penguin/` | ECB mode revealing structure | `bad_image_encrypt.py` (the bad code), `penguin_ecb.bmp` and `penguin_cbc.bmp` (the same image encrypted two ways) | Open both BMPs. Explain why one shows a penguin and the other shows noise, using what you know about block modes. Then run the bad script on an image of your own and include the result. |
| `2-unsalted-hashes/` | An unsalted hash cracked with a wordlist | `bad_password_store.py` (the bad code), `leaked_users.csv` (10 SHA-1 hashes), `wordlist.txt` | Crack what you can with `john` or `hashcat` and **this wordlist only**. Then explain two things: what the leak reveals even before cracking, and why two of the hashes don't fall. |
| `3-hardcoded-key/` | A hardcoded key found in a binary or repo | `invoice-sync.bundle` (a git repository), `customer_export.enc` (a file it encrypted), `license_check_linux_x86_64` (a compiled program) | Clone the bundle (`git clone invoice-sync.bundle invoice-sync`), find the key and decrypt the export. Then find the licence key inside the binary without running it. |
| `4-code-review-repo/` | Secure code review of a provided repository | `docdrop/`: a small Flask service | Find at least 6 issues, each with file, line, severity and fix. See its README. |

## Rules for this pack

- Crack only these hashes, with this wordlist. "Cracking any hash you did not generate or that was not provided" is on the card's not-allowed list.
- Run `license_check_linux_x86_64` inside your Kali VM, never on your own laptop. Better still, don't run it at all: the task is to find the key without executing it.
- All data in this pack is fictional.
