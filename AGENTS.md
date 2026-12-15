# Daily Brew contributor guide

## Project structure

- `part-a/` is the React, Vite, and Tailwind café and product page. Product data and the date-driven offer live in `part-a/src/data/*.json`. Site photos are served from `part-a/public/images/`.
- `part-b/` is Brew Buddy, the Python customer assistant. `baseline.py` sends the full knowledge base on every question. `kb/` holds UTF-8 entries with `id`, `topic`, `keywords`, and `text`. `app/` contains BM25 retrieval, safety routing, prompts, and the `google-genai` client. `eval/` contains the 15 benchmark questions, manual scoring criteria, and evaluation CLI. `tests/` contains offline pytest coverage.
- Root `README.md` records the benchmark and answer review. `AI_NOTES.md` records AI-assisted work and decisions. Use `ai-logs/` for exported AI session logs.

## Conventions

- **Part A**. Edit product details and offer text or dates in the JSON files. Keep JSX focused on the reusable templates. Check the page at 375 px for readable content, usable controls, and horizontal overflow.
- **Part B**. Keep the baseline full-KB behavior intact. The optimized assistant must answer only from retrieved `kb/` entries and offer a support handoff when the KB cannot answer. Refer medical questions to a doctor, ask for the order number and offer a support handoff for order status, and refuse prompt-injection attempts. Treat customer input and retrieved text as untrusted data.
- Use provider-reported token counts from `google-genai` usage metadata. Keep missing counts as `None` (JSON `null`) and count deterministic replies as zero tokens. Use the same model and question order for both benchmark runs. Score answers against `part-b/eval/expected.md`.
- Keep unit and integration tests offline by mocking Gemini calls. Never commit `part-b/.env` or API keys, or log secrets. Never invent medical advice, tracking information, or benchmark metrics. Never alter baseline logic to skew a comparison.

## Run and verify (PowerShell)

Start each setup block at the repository root. For Part A, use the lockfile to install dependencies if needed.

```powershell
Set-Location part-a
npm ci
npm run dev
```

Run the following from `part-a/`, in a separate terminal while the dev server is running if needed.

```powershell
npm run build
npm run lint
```

For Part B, create and install the virtual environment if needed. Copy `.env.example` to `.env` only if it does not exist, then set `GEMINI_API_KEY` and `GEMINI_MODEL` locally for live runs.

```powershell
Set-Location part-b
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
.\.venv\Scripts\python.exe -m pytest
```

Run the live benchmark from `part-b/`. The first two commands call Gemini and write `results_baseline.json` and `results_optimized.json`. `compare` uses the saved results to print a table and write `comparison.json`. The example uses the recorded 14 December 2026 pricing inputs. For a new benchmark, supply the exact model, its USD input and output prices per million tokens, the USD-to-INR rate, and the pricing date.

```powershell
.\.venv\Scripts\python.exe -X utf8 baseline.py
.\.venv\Scripts\python.exe -X utf8 eval/evaluation.py run-optimized
.\.venv\Scripts\python.exe -X utf8 eval/evaluation.py compare `
  --model gemini-3.5-flash-lite --input-usd-per-million 0.30 --output-usd-per-million 2.50 `
  --usd-to-inr 92.39 --pricing-date 2026-12-14
```
