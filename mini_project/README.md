# MARKETING CAMPAIGN PERFORMANCE REPORTER
Live App: https://ie5vyedybv7ytkgvev8byk.streamlit.app/

# AI-24: Marketing Campaign Performance Reporter

## Problem Statement
Marketing teams often track campaign performance across raw spreadsheets or CSV exports containing metrics such as impressions, clicks, conversions, ad spend, and revenue. Manually analyzing these numbers, spotting underperforming channels, and writing clear stakeholder summaries is slow and error-prone.

The **AI-24 Marketing Campaign Performance Reporter** solves this by allowing users to upload campaign data, automatically computing key performance indicators (KPIs), and generating a structured, plain-English AI performance report with actionable recommendations.

* **Target Users:** Marketing analysts, small business owners, and campaign managers.
* **Input:** A CSV file containing campaign data such as campaign ID, channel, start date, spend, impressions, clicks, and conversions.
* **Output:** Calculated KPIs (Click-Through Rate, Conversion Rate, Cost Per Click, and Cost Per Conversion), channel-wise performance summaries, visual charts, and an AI-generated performance report with recommendations.

---

## Test results

* **CSV Upload & Validation (TC-01):** Uploaded `campaigns.csv` (5.3 KB) containing multi-channel campaign rows. The app validated the file cleanly (`CSV file is valid!`) and loaded the dataset without upload errors.
* **KPI & Channel Metrics Calculation (TC-02):** Verified campaign-level and channel-level metrics (CTR, conversion rate, CPC, and cost per conversion) across Google, Email, LinkedIn, YouTube, Instagram, and Facebook. Both summary tables and the Spend and Conversions bar charts rendered properly.
* **AI Executive Report & Recommendations (TC-03):** Clicked **Generate AI Report** on the loaded dataset. The app sent the summary to the AI step and generated an Executive Summary, Budget Shift Recommendations, and a 5-Slide Presentation Outline.
* **Edge & Missing Values Check (TC-04):** The application checks for empty CSV files and missing required columns. It also handles zero denominators during KPI calculations to avoid division-by-zero errors. Additional validation for missing values and invalid numeric inputs can be implemented to improve data reliability.
* **Visual Proof:** Refer to `test-results.pdf` for screenshots and evidence of the application's testing and output.


## Workflow & Prompts

### Application Workflow
1. **Data Input:** The user uploads a CSV file containing marketing campaign data through the Streamlit application.
2. **Validation & Preprocessing:** The application checks whether the uploaded CSV file is empty and verifies that all required columns are present before processing the data.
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
1. Executive Summary
   - Write a concise summary of the best and worst campaign performance.
   - Maximum 200 words.

2. Budget Shift Recommendations
   - Recommend reasonable budget shifts between channels.
   - Give a short reason for each recommendation.
   - Clearly label these as suggestions.

3. 5-Slide Presentation Outline
   - Create exactly 5 slides.
   - Give each slide a title and 2–3 bullet points.

CONSTRAINTS:
- Use only the figures provided in DATA; do not fabricate metrics.
- Keep the tone clear, objective, and easy to scan with bullet points.
