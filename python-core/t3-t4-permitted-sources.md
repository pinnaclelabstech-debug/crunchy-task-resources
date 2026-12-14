# Python Core T3 and T4 — sources you are allowed to use

T3 says "a permitted public source". Here is what that means, and a list you can pick from without asking. T4's *fetch* stage can use the same sources.

## Option A — sites built for scraping practice (best for T3)

These sites exist so learners can scrape them. They are the safe default.

| Site | What's on it | Good for |
|---|---|---|
| `https://books.toscrape.com` | 1,000 books across 50 pages, with prices, ratings, stock and categories | Pagination, following links to detail pages, cleaning prices |
| `https://quotes.toscrape.com` | Quotes, authors and tags over 10 pages, plus author pages | Pagination, nested pages, tag lists |
| `https://www.scrapethissite.com/pages/` | Sandbox pages: country data, hockey team stats (paginated forms), AJAX pages | Forms, query parameters, JavaScript-loaded data |

You still have to read `robots.txt` and write SCOPE.md first. That step is the habit being taught, and it applies to practice sites too.

## Option B — public APIs with no key (good for T4, also fine for T3)

If a site has a public API, use the API instead of scraping its HTML. Scraping a site that offers an API is one of the "watch out" items on the card.

| API | Base URL | Notes |
|---|---|---|
| Open-Meteo (weather) | `https://api.open-meteo.com/v1/forecast` | No key. Ideal for a daily T4 pipeline: fetch Kolkata's forecast, store it, chart the week. |
| Open Library | `https://openlibrary.org/search.json` | No key. Send a real User-Agent with a contact address. |
| REST Countries | `https://restcountries.com/v3.1/all?fields=name,population,region` | No key. Ask only for the fields you need. |
| PokeAPI | `https://pokeapi.co/api/v2/` | No key. Asks users to cache responses. Do it. |
| Hacker News | `https://hacker-news.firebaseio.com/v0/` | No key. One request per item, so the rate limit matters. |

## Option C — your own choice

Allowed if all of these are true. Write each one down in SCOPE.md:

1. `robots.txt` allows the paths you will fetch.
2. The site's terms of use do not forbid automated access.
3. No login is needed, and you collect **no personal data** (names of private people, phone numbers, emails, addresses).
4. You keep at least 1 second between requests, and you back off when you get a 429 or 503.

If you're unsure about any of the four, use Option A.

## Never allowed

E-commerce sites that forbid scraping in their terms (most of them do), job portals, social networks, anything behind a login, government sites with personal records, and your college ERP.
