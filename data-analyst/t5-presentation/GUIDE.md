# Data Analyst T5 — the stakeholder session

## Booking your slot

- When Task 5 opens, the booking link for presentation slots is posted on your dashboard (Announcements) and pinned in the Data Analyst channel on Discord.
- Slots are 20 minutes on Google Meet: 10 minutes for you, 5 minutes of challenge, 5 minutes of feedback.
- Book at least **3 days before** the Task 5 deadline. Slots in the last week fill first.
- Send your 5 slides (PDF) and repo link **24 hours before** your slot. Your "stakeholder" reads them first. That's the point.
- If you can't attend live, record the 10-minute presentation (screen + your voice, camera optional) and submit it with your slides. Your mentor replies with five written challenge questions, and you answer them in writing within 48 hours. Live is better practice for interviews; both count.

## What the stakeholder will do

They have read your slides, they are busy, and they are not convinced. Expect questions like:

- "How do you know this isn't just seasonality?"
- "What would change your mind?"
- "If we do what you recommend and you're wrong, what does it cost us?"
- "Why this dataset? Who collected it, and what's missing from it?"
- "Your sample is small. Why should I trust the confidence you've stated?"

They won't try to trick you. They will keep pushing until they find the edge of what you know. Saying "I don't know, and here's how I'd find out" is a good answer.

## Five slides, no more

| # | Slide | The one question it answers |
|---|---|---|
| 1 | The question | What decision does this help someone make? |
| 2 | The method | What data, and what did you do to it? One slide, not five. |
| 3 | The finding | What's true, with the one chart that proves it? |
| 4 | The recommendation | What should they do, how confident are you, and what does being wrong cost? |
| 5 | The caveats | What could make this wrong? |

Titles are sentences that state the finding ("Home-collection bookings take 9 hours longer to report"), not labels ("Turnaround analysis").

## Choosing the dataset

T5 lets you pick your own dataset. It must be public, have at least 1,000 rows, and contain no personal data. Good places to look: data.gov.in, the World Bank open data catalogue, Kaggle datasets (check the licence), and the Reserve Bank of India's DBIE. You may also go back to your T1 dataset and ask a new question of it.

## Before your slot

- [ ] Pipeline reruns from raw data in one command (`make all`, `python run.py`, or a notebook that runs top to bottom)
- [ ] Slides PDF and repo link sent 24 hours ahead
- [ ] The three hardest questions written down, with your answers
- [ ] One rehearsal out loud, timed, under 10 minutes
