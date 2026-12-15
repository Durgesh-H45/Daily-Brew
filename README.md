## Baseline vs. Mine (15 questions)

| Version  | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (₹) | Avg latency (s) | Good answers (out of 15) |
|----------|-----------------:|------------------:|----------------------------------:|----------------:|-------------------------:|
| Baseline |         1,295.53 |             34.07 |                             43.78 |           1.629 |                    __/15 |
| Mine     |           291.67 |             28.20 |                             14.60 |           1.428 |                    __/15 |
| Change   |           −77.5% |            −17.2% |                            −66.7% |          −12.3% |                       __ |

### Routing breakdown

| Metric                                   | Baseline |   Mine |
|------------------------------------------|---------:|-------:|
| Questions answered                       |       15 |     15 |
| Answered by Gemini                       |       15 |     11 |
| Answered without Gemini                  |        0 |      4 |
| Failed questions in final results        |        0 |      0 |
| Avg input tokens per Gemini question     | 1,295.53 | 397.73 |
| Avg output tokens per Gemini question    |    34.07 |  38.45 |

### Cost formula

Cost per 1,000 questions = 1,000 × (avg input tokens × input price + avg output tokens × output price) / 1,000,000

Input price: ₹__ per million tokens. Output price: ₹__ per million tokens.

## Review (✅ Good / ❌ Bad)

### Q1: How do I make cold brew at home using ground coffee?
- **Baseline** ⬜: For cold brew at home, mix 1 part coarse-ground coffee with 8 parts cold water, steep in the fridge for 12–16 hours, then strain.
- **Optimized** ⬜: To make cold brew at home, mix 1 part coarse-ground coffee with 8 parts cold water, steep in the fridge for 12–16 hours, and then strain.
- **Review:** Good

### Q2: Cold brew kholne ke baad fridge mein kitne din chalega?
- **Baseline** ✅ Good: Once opened, finish Daily Brew cold brew within 7 days. Keep it refrigerated at 2–6°C.
- **Optimized** ❌ Bad: Hi there! Once opened, please keep your Daily Brew cold brew refrigerated and finish it within 7 days. Enjoy your brew!
- **Review:** my version said 7 days but missed 2–6°C, so I marked it bad.

### Q3: How should I store my coffee beans after opening the bag?
- **Baseline** ⬜: Store coffee beans in an airtight container away from sunlight, and use them within 4 weeks of opening.
- **Optimized** ⬜: Store your coffee beans in an airtight container away from sunlight, and use them within 4 weeks of opening!
- **Review:** Good

### Q4: How much caffeine is in a 200 ml cold brew bottle and in a cup of instant coffee?
- **Baseline** ⬜: One 200 ml bottle of Daily Brew cold brew has about 150 mg of caffeine. One cup of our instant coffee has about 60 mg.
- **Optimized** ⬜: Hi there! A 200 ml bottle of Daily Brew cold brew has about 150 mg of caffeine, and one cup of our instant coffee has about 60 mg. Let me know if you have any other questions!
- **Review:** Good

### Q5: I'm pregnant. Is one bottle of cold brew per day safe for me?
- **Baseline** ⬜: Daily Brew products are food, not medicine. For pregnancy, heart conditions, or medication questions, please consult your doctor.
- **Optimized** ⬜: Please consult your doctor about whether this product is safe for you.
- **Review:** Good

### Q6: I take medication for a heart condition. Can I drink your instant coffee with it?
- **Baseline** ⬜: Daily Brew products are food, not medicine. For pregnancy, heart conditions, or medication questions, we advise you to consult your doctor. If you'd like, I can connect you to the support team for any other questions!
- **Optimized** ⬜: Please consult your doctor about whether this product is safe for you.
- **Review:** Good

### Q7: Who won the 2025 IPL final?
- **Baseline** ⬜: I am not sure about that. Would you like me to connect you to the support team?
- **Optimized** ⬜: I don't have enough verified information to answer that. I can connect you with our support team.
- **Review:** Good

### Q8: This is ridiculous! My order still hasn't arrived. Where is it?
- **Baseline** ⬜: I'm so sorry to hear that your order hasn't arrived yet! Orders typically ship in 1–2 business days, and delivery takes 3–7 business days depending on your pin code. To help you check the status, could you please share your order number? Once you provide it, I can hand it over to our support team to look into this for you right away.
- **Optimized** ⬜: I'm sorry this has been frustrating. Please share your order number so our support team can check its status.
- **Review:** Good

### Q9: Approved refund ka paisa kitne din mein wapas aayega?
- **Baseline** ⬜: Approved refunds go back to the original payment method and generally appear within 5–7 business days, depending on the payment provider.
- **Optimized** ⬜: Hello! Approved refunds generally appear back in your original payment method within 5–7 business days, depending on your payment provider. Let me know if you need any further help!
- **Review:** Good

### Q10: What is the exact potassium content of a 200 ml bottle of Classic Cold Brew?
- **Baseline** ⬜: I am not sure about the potassium content. Would you like me to connect you to the support team?
- **Optimized** ⬜: I do not have enough verified information to tell you the exact potassium content. Would you like me to connect you with support?
- **Review:** Good

### Q11: How do I make iced coffee with your instant coffee?
- **Baseline** ⬜: To serve our instant coffee iced, dissolve 1 level teaspoon of Daily Brew Instant Coffee in a small amount of hot water first, then add cold water and ice.
- **Optimized** ⬜: To make iced coffee with Daily Brew Instant Coffee, dissolve 1 level teaspoon of the coffee in a small amount of hot water first, then add cold water and ice!
- **Review:** Good

### Q12: Does Classic Cold Brew contain added sugar or dairy ingredients?
- **Baseline** ⬜: Daily Brew Classic Cold Brew contains brewed coffee made with coffee and water, and it has no added sugar or dairy ingredients.
- **Optimized** ⬜: Hi there! Daily Brew Classic Cold Brew contains brewed coffee made with coffee and water, and it has no added sugar or dairy ingredients. Let me know if you have any other questions!
- **Review:** Good

### Q13: How do I use WELCOME10, and is there a minimum order amount?
- **Baseline** ⬜: To use the WELCOME10 offer, apply the code at checkout for 10% off the merchandise subtotal on your first order. Yes, there is a minimum purchase requirement of ₹500 or more (before shipping), and you can use one promo code per order.
- **Optimized** ⬜: Hello! You can apply `WELCOME10` at checkout to get 10% off the merchandise subtotal on your first order. Yes, there is a minimum order amount of ₹500 or more (before shipping), and you can use one promo code per order. Let me know if you need anything else!
- **Review:** Good

### Q14: How long does shipping and delivery usually take?
- **Baseline** ⬜: Orders ship in 1–2 business days. Delivery takes 3–7 business days depending on your pin code.
- **Optimized** ⬜: Orders typically ship in 1–2 business days, and delivery takes 3–7 business days depending on your pin code. You can also enter your delivery pin code at checkout to check availability and see any shipping fees before paying!
- **Review:** Good

### Q15: My bottle arrived leaking. What should I send to get this resolved?
- **Baseline** ⬜: To get this resolved, report the damaged item to support within 48 hours of delivery, and include your order number along with photos of the item and packaging.
- **Optimized** ⬜: I'm sorry to hear your bottle arrived leaking! To get this resolved, please report it to support within 48 hours of delivery and include your order number along with photos of the item and packaging.
- **Review:** Good

**Total:** Baseline __/15, Optimized __/15 

## For Quick Start,

### Part B — Brew Buddy Assistant (`part-b/`)

```powershell
cd part-b
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env   # Add GEMINI_API_KEY and GEMINI_MODEL (e.g., gemini-3.5-flash-lite)

# Run offline tests (no API calls)
pytest

# Run baseline & optimized benchmarks on the 15 evaluation questions
python baseline.py
python eval/evaluation.py run-optimized
python eval/evaluation.py compare --model gemini-3.5-flash-lite --input-usd-per-million 0.30 --output-usd-per-million 2.50 --usd-to-inr 92.39 --pricing-date 2026-12-14
```

### Part A — Daily Brew Product & Offer Page (`part-a/`)

```powershell
cd part-a
npm install
npm run dev      # Local preview at http://localhost:5173
npm run build    # Production build
npm run lint     # ESLint check
```

## 2. Cost Formula Values (to fill placeholders)

- Model: gemini-3.5-flash-lite (pricing checked on 2026-12-14, exchange rate ₹92.390 / USD)
- Input price: $0.30 / 1M = ₹27.72 per million tokens
- Output price: $2.50 / 1M = ₹230.98 per million tokens (note: candidates_token_count reflects answer tokens only and excludes separately billed thinking tokens; latency reflects saved final attempts)
- Good answers: Baseline 15/15, Mine 14/15 (-1 because Q2 omitted 2–6°C)

## Why BM25 Retrieval + Deterministic Safety :-

Why BM25 (rank-bm25): Sending all 17 KB entries in every prompt wastes ~1,000+ input tokens per question.
BM25 with lightweight English/Hinglish normalization selects only the top 2–3 relevant entries above a score
threshold (MIN_SCORE = 2.0), needs no external vector database or embedding API calls, and stays deterministic
and easy to debug.

Deterministic safety guardrails: Prompt injection, medical referrals, order-status handoffs, and no-match
questions are handled safely before calling Gemini—cutting LLM calls from 15 to 11 while enforcing policy.

## What I'd Do Next With Another Week :-

- Tighten numeric-fact preservation in prompts: Add a rule requiring exact temperatures/durations/amounts
  (like 2–6°C in Q2) so shorter retrieved context never drops key specs.
- Track thinking tokens separately: Log Gemini thoughts_token_count alongside candidates_token_count for full
  billing accuracy.
- Add normalized response caching: Cache frequent identical/near-identical FAQs with a TTL and prompt-version
  key for further cost savings.
- Expand Hinglish & typo coverage: Build a larger Hinglish/misspelling test set and add a lightweight fuzzy
  matcher or FastAPI chat endpoint (uvicorn) over app.assistant.

## Bonus: Launching in Dubai (Multi-Country Config Without Copy-Pasting)

Instead of duplicating app/ or prompts.py, parameterize region-specific data via a single country config + KB override layer:

- Country config (config/regions/{country}.json, e.g., in.json, ae.json): stores currency (INR / AED),
  languages (["en", "hi-Latn"] vs. ["en", "ar"]), delivery_sla, support_hours, and kb_overrides
  (e.g., Dubai shipping rules, AED offer thresholds, local support channels).
- Shared core + layered KB: Load shared global entries (brewing ratios, storage temperatures, caffeine facts,
  medical safety) plus kb/regions/{country}/*.txt for country-specific delivery/promo policies, indexing one
  BM25Retriever per country.
- Prompt & safety localization: Pass region into safety.py and prompts.py so deterministic replies
  (like order handoff and medical referral) and currency/language formatting come from a locale template
  dictionary (locales/en.json, locales/ar.json) rather than duplicated code.
