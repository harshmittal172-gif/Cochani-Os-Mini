# 📊 Cochani OS Mini — AI Operations Assistant

Turn messy operational data into decisions. Upload a sales/inventory CSV and get instant, LLM-generated insights on a live dashboard.

Built as a working demonstration of the system I engineered at Cochani London — where I replaced notebook-based reporting with a live operational intelligence platform across 5 sites.

---

## What it does

- **Upload** a CSV of sales / inventory data
- **Visualise** key metrics instantly (revenue, units, by location)
- **Generate AI insights** — the app summarises the data, sends it to an LLM via API, and returns 3 specific, actionable recommendations a manager could act on this week

## Why I built it

I'm a commercial operator who builds the tools, not just uses them. At Cochani London I took a £1.3M business from gut-feel reporting to a live intelligence system. This project is a miniature, shareable version of that idea — proving I can go from a raw API to a working tool that drives a decision.

## Tech stack

- **Python** — core logic and data processing (pandas)
- **Anthropic Claude API** — the LLM reasoning layer
- **Streamlit** — live dashboard running on localhost

## Run it locally

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-key-here"
streamlit run app.py
```

Open `http://localhost:8501` and upload `sample_data.csv` to try it.

## What I learned

- Handling the full **API-to-output journey** — auth, request structure, parsing responses
- Designing prompts that turn raw data into **commercially useful** output
- Keeping API keys in environment variables, never in code
- Building a usable interface for a non-technical end user

---

*Built by Divyansh Mittal — Commercial & Operations Manager, MBA Candidate (Brunel). [LinkedIn](https://linkedin.com/in/divyansh-mittal)*
