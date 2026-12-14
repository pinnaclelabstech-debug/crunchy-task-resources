# Full Stack Developer T1 — the codebase you're handed

`src/orders.js` runs orders for a small café: the menu, carts, coupons, stock checks and receipts. It was written in ES5 for an old till, and the tablet app and website still call it. It works. Mostly.

## Start

```bash
npm install
npm test        # 2 failures expected
```

Node 20 or newer.

## The rules

- **There are four bugs.** Two tests in `tests/orders.test.js` fail as handed to you, and each points at one. The other two have no test. Find them by reading the code. Think about what happens on the second call, and on the error path.
- Every test in `tests/orders.test.js` must pass at the end, **unchanged**. Write your own tests for the two uncovered bugs in a new file.
- Fix first, modernise second, and keep the suite green after each commit.
- Don't rewrite from scratch, and don't add libraries.
- When you split into ES modules, keep `src/orders.js` as the entry point: it must still export everything it exports today, because other code imports it. Babel is set up so the tests work whether `src/` is CommonJS or ES modules.

## What "modernised" means here

The card lists it: `const`/`let`, async/await instead of callbacks, `map`/`filter`/`reduce` where they read better (plus one loop you kept, and why), immutable updates, ES modules. If you change a function from callbacks to Promises, keep the callback version working too, or change the tests' *callers* in your own test file. The provided file must still pass as-is.
