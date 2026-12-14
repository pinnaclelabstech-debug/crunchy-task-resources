# AI Engineer T3 and T5 — getting LLM access without paying

You do not need a paid API key to finish T3 or T5. Pick one of these paths and write the choice in your README.

## Path A — fully local, ₹0 (recommended for T3)

| Piece | Use |
|---|---|
| LLM | [Ollama](https://ollama.com) running a small open model (a 3B–8B instruct model runs on a laptop with 8–16 GB RAM) |
| Embeddings | `sentence-transformers` with `all-MiniLM-L6-v2` |
| Vector store | Chroma or FAISS |

**Cost per query** on this path: report ₹0 API cost *plus* the measured seconds of compute per query on your machine, and say what hardware that was. That is a real answer to the card's cost requirement. Then add one line estimating what the same traffic would cost on a hosted API, using that provider's published per-token price.

If your laptop can't run a model, run Ollama inside a free Colab GPU session instead.

## Path B — a hosted API's free tier

Google's Gemini API has a free tier you get with a Google account through Google AI Studio. Limits are per minute and per day, so build your eval harness to wait and retry on HTTP 429. Free-tier prompts may be used to improve the provider's products. Read the terms, and don't send anything private.

Other providers' free tiers change often. If you use one, put its name, the limit you hit and the date in EVAL.md.

## Path C — paid API

Allowed, but set a hard spend limit in the provider's dashboard **before** you create the key. The card's "cost ceiling" requirement for T5 starts here.

## Rules that apply on every path

- The API key lives in `.env`, which is in `.gitignore`. Commit `.env.example` with the variable name only.
- Never put a key in frontend code, a notebook output cell or a screenshot.
- For T5's deployed app, the key sits on the server side only, and the per-user rate limit and spend ceiling are enforced there.
