MARKETING CAMPAIGN PERFORMANCE REPORTER
Live App: https://ie5vyedybv7ytkgvev8byk.streamlit.app/

# AI-24: Marketing Campaign Performance Reporter

## Problem Statement
Marketing teams often track campaign performance across raw spreadsheets or CSV exports containing metrics such as impressions, clicks, conversions, ad spend, and revenue. Manually analyzing these numbers, spotting underperforming channels, and writing clear stakeholder summaries is slow and error-prone.

The **AI-24 Marketing Campaign Performance Reporter** solves this by allowing users to upload or input campaign data, automatically computing key performance indicators (KPIs), and generating a structured, plain-English AI performance report with actionable recommendations.

* **Target Users:** Marketing analysts, small business owners, and campaign managers.
* **Input:** Structured campaign data (CSV/table or form inputs with metrics like impressions, clicks, conversions, spend, and revenue).
* **Output:** Calculated KPIs (CTR, CPC, conversion rate, ROAS/ROI) plus an AI-generated executive summary, channel highlights, and next-step recommendations.

---

## Workflow & Prompts

### Application Workflow
1. **Data Input:** User provides campaign metrics via file upload or form entry.
2. **Validation & Preprocessing:** The app checks for required columns, missing values, and non-numeric or negative entries.
3. **KPI Computation:** Python/Pandas calculates core campaign metrics accurately before calling the AI model (so the AI interprets verified numbers instead of doing raw math).
4. **Prompt Construction:** Verified summary metrics and channel breakdowns are inserted into a structured prompt template.
5. **AI Report Generation:** The app sends the request to the LLM API and handles the response cleanly (including error handling if the request fails or times out).
6. **Report Display:** The final formatted performance report is rendered in the UI for review.

### Core Prompt Template Used by the App
```text
ROLE:
You are a senior marketing analytics strategist.

TASK:
Analyze the verified marketing campaign metrics provided below and generate a concise, stakeholder-ready performance report.

DATA:
{computed_campaign_metrics_summary}

REQUIREMENTS:
1. Executive Summary (2–3 sentences highlighting overall performance).
2. Top Performing Channels/Campaigns (cite exact numbers from the data).
3. Underperforming Areas & Potential Causes (do not invent data not present in the input).
4. Actionable Recommendations (3 specific next steps to improve ROI/ROAS).

CONSTRAINTS:
- Use only the figures provided in DATA; do not fabricate metrics.
- Keep the tone clear, objective, and easy to scan with bullet points.
-
