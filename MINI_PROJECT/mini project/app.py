import streamlit as st
import pandas as pd
from groq import Groq

st.title("Marketing Campaign Performance Reporter")

st.write("Welcome! Upload your campaign data to analyze marketing performance.")

uploaded_file = st.file_uploader(
    "Upload your campaigns.csv file",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        data = pd.read_csv(uploaded_file)

        required_columns = [
            "campaign_id",
            "channel",
            "start_date",
            "spend",
            "impressions",
            "clicks",
            "conversions"
        ]

        missing_columns = [
            column for column in required_columns
            if column not in data.columns
        ]

        if data.empty:
            st.error("The uploaded CSV file is empty.")

        elif missing_columns:
            st.error(
                "Missing required columns: "
                + ", ".join(missing_columns)
            )

        else:
            st.success("CSV file is valid!")

            # -----------------------------
            # KPI CALCULATIONS
            # -----------------------------

            # CTR
            data["CTR"] = data.apply(
                lambda row: (row["clicks"] / row["impressions"]) * 100
                if row["impressions"] != 0
                else None,
                axis=1
            )

            # Conversion Rate
            data["Conversion Rate"] = data.apply(
                lambda row: (row["conversions"] / row["clicks"]) * 100
                if row["clicks"] != 0
                else None,
                axis=1
            )

            # Cost Per Click
            data["Cost Per Click"] = data.apply(
                lambda row: row["spend"] / row["clicks"]
                if row["clicks"] != 0
                else None,
                axis=1
            )

            # Cost Per Conversion
            data["Cost Per Conversion"] = data.apply(
                lambda row: row["spend"] / row["conversions"]
                if row["conversions"] != 0
                else None,
                axis=1
            )

            # -----------------------------
            # KPI TABLE
            # -----------------------------

            kpi_table = data[
                [
                    "campaign_id",
                    "channel",
                    "spend",
                    "impressions",
                    "clicks",
                    "conversions",
                    "CTR",
                    "Conversion Rate",
                    "Cost Per Click",
                    "Cost Per Conversion"
                ]
            ].copy()

            kpi_table = kpi_table.sort_values(
                by="Cost Per Conversion",
                ascending=True,
                na_position="last"
            )

            st.subheader("Campaign KPI Report")
            st.dataframe(kpi_table)

            # -----------------------------
            # CHANNEL PERFORMANCE
            # -----------------------------

            channel_summary = data.groupby("channel").agg(
                spend=("spend", "sum"),
                impressions=("impressions", "sum"),
                clicks=("clicks", "sum"),
                conversions=("conversions", "sum")
            ).reset_index()

            # Channel CTR
            channel_summary["CTR"] = channel_summary.apply(
                lambda row: (row["clicks"] / row["impressions"]) * 100
                if row["impressions"] != 0
                else None,
                axis=1
            )

            # Channel Conversion Rate
            channel_summary["Conversion Rate"] = channel_summary.apply(
                lambda row: (row["conversions"] / row["clicks"]) * 100
                if row["clicks"] != 0
                else None,
                axis=1
            )

            # Channel Cost Per Click
            channel_summary["Cost Per Click"] = channel_summary.apply(
                lambda row: row["spend"] / row["clicks"]
                if row["clicks"] != 0
                else None,
                axis=1
            )

            # Channel Cost Per Conversion
            channel_summary["Cost Per Conversion"] = channel_summary.apply(
                lambda row: row["spend"] / row["conversions"]
                if row["conversions"] != 0
                else None,
                axis=1
            )

            st.subheader("Channel Performance Summary")
            st.dataframe(channel_summary)

            # -----------------------------
            # CHARTS
            # -----------------------------

            chart_data = channel_summary.set_index("channel")

            st.subheader("Spend by Channel")
            st.bar_chart(chart_data["spend"])

            st.subheader("Conversions by Channel")
            st.bar_chart(chart_data["conversions"])

            # -----------------------------
            # GROQ AI REPORT
            # -----------------------------

            st.subheader("AI Executive Report")

            if st.button("Generate AI Report"):

                try:
                    # Get valid campaigns
                    valid_kpis = kpi_table.dropna(
                        subset=["Cost Per Conversion"]
                    )

                    # Best 5 campaigns
                    best_campaigns = valid_kpis.head(5)

                    # Worst 5 campaigns
                    worst_campaigns = valid_kpis.tail(5)

                    best_text = best_campaigns.to_string(
                        index=False
                    )

                    worst_text = worst_campaigns.to_string(
                        index=False
                    )

                    channel_text = channel_summary.to_string(
                        index=False
                    )

                    prompt = f"""
You are a marketing performance analyst.

Use ONLY the computed KPI information provided below.

IMPORTANT RULES:
- Do NOT recalculate any KPI.
- Do NOT invent numbers.
- Use only the supplied data.
- If a value is missing, say N/A.
- Budget recommendations are suggestions, not guarantees.

BEST CAMPAIGNS:
{best_text}

WORST CAMPAIGNS:
{worst_text}

CHANNEL PERFORMANCE:
{channel_text}

Create an executive marketing report with exactly these sections:

1. Executive Summary
Write a concise summary of the best and worst campaign performance.
Maximum 200 words.

2. Budget Shift Recommendations
Recommend reasonable budget shifts between channels.
Give a short reason for each recommendation.
Clearly label these as suggestions.

3. 5-Slide Presentation Outline
Create exactly 5 slides.
For each slide, give a title and 2-3 bullet points.

Use only the information supplied above.
"""

                    # Read API key securely
                    api_key = st.secrets["GROQ_API_KEY"]

                    # Connect to Groq
                    client = Groq(api_key=api_key)

                    # Generate AI response
                    response = client.chat.completions.create(
                        model="openai/gpt-oss-120b",
                        messages=[
                            {
                                "role": "system",
                                "content": (
                                    "You are a careful marketing analyst. "
                                    "Use only the supplied computed data."
                                )
                            },
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        temperature=0.2
                    )

                    # Display AI report
                    ai_report = response.choices[0].message.content

                    st.markdown(ai_report)

                    st.info(
                        "AI recommendations are suggestions, not guarantees."
                    )

                except Exception:
                    st.error(
                        "Unable to generate the AI report. "
                        "Please check the Groq connection and try again."
                    )

    except Exception:
        st.error(
            "Unable to read the CSV file. "
            "Please upload a valid CSV."
        )
