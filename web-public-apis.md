# Public APIs you can use — Frontend T3 and Full Stack Developer T3

The card says "a public API (no key required)". All of these work from the browser with `fetch` and need no sign-up. Check the API's own docs for current limits before you build.

| API | Try this URL | Good for |
|---|---|---|
| Open-Meteo (weather) | `https://api.open-meteo.com/v1/forecast?latitude=22.57&longitude=88.36&hourly=temperature_2m` | Charts, loading states, simple filtering |
| Open Library (books) | `https://openlibrary.org/search.json?q=satyajit+ray` | Search with debounce, pagination (`&page=2`), empty results |
| REST Countries | `https://restcountries.com/v3.1/region/asia?fields=name,capital,population,flags` | Filtering and sorting a list |
| PokeAPI | `https://pokeapi.co/api/v2/pokemon?limit=20&offset=0` | Pagination and infinite scroll |
| Hacker News | `https://hacker-news.firebaseio.com/v0/topstories.json` | Many requests at once, slow loading and race conditions |
| JSONPlaceholder (fake data) | `https://jsonplaceholder.typicode.com/posts` | Practising POST/PUT/DELETE and optimistic updates. Writes are faked, which makes it ideal for rollback. |
| The Met Museum | `https://collectionapi.metmuseum.org/public/collection/v1/search?q=bengal` | Images, slow responses and missing fields |

## Forcing each state (you need all four)

- **Loading:** DevTools → Network → throttle to "Slow 3G".
- **Error:** DevTools → Network → right-click the request → "Block request URL", or go offline.
- **Empty:** search for something that returns nothing (`q=zzzzqqq`).
- **Success:** the normal case.

Escape every value the API gives you before it goes into the page. Use `textContent`, or create elements; never `innerHTML` with API data.
