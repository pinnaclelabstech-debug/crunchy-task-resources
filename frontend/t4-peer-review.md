# Frontend T4 — the peer review

## Finding a partner

- Anybody building a portfolio counts: somebody in your batch (ask in Discord), a classmate, a friend.
- **No partner after three days? Do it alone, and it counts the same.** Pick a portfolio with public code on GitHub. Write your 5 comments about it in your own repo as `REVIEW-GIVEN.md`, with a link to the site. Don't open issues or pull requests on a stranger's repo for this. Then review your own site the same way, a day after you last touched it, in `REVIEW-OF-MINE.md`: 5 comments, and what you did about each.

## How it works

1. Open a pull request on your portfolio repo from a branch (e.g. `review`) into `main`, even if the branch only adds a `REVIEW.md` saying "ready for review". The PR is where comments go.
2. Add your partner as a reviewer, or post the PR link to them.
3. Your partner leaves **at least 5 substantive comments** on your PR. You leave at least 5 on theirs.
4. Reply to each comment you receive: fixed (link the commit), won't fix (say why), or question.
5. Put links to the review you gave and the one you received in your T4 README.

## What makes a comment "substantive"

| Counts | Doesn't count |
|---|---|
| "This button has no visible focus state. Tab to it and it disappears." | "Nice!" |
| "The hero image is 2.4 MB. Lighthouse flags it as the LCP element." | "Looks good to me" |
| "The project write-up says what it does but not what was hard. That's the part a recruiter reads." | "Typo" (unless it's on a heading) |
| "`alt` on the profile photo is 'photo'. Describe it or make it decorative." | Reformatting someone's code to your taste |

Check at least: keyboard navigation, Lighthouse mobile scores, the write-ups, image sizes, and how the link preview looks when shared. Be specific, be kind, and suggest a fix where you can.

Do your review early. Your partner needs time to act on it, and so do you.
