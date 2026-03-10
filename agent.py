from groq import Groq
import pandas as pd
import os

# Initialize Groq client
client = Groq(
    api_key=os.getenv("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")
)

def answer_query(question, deals_df, work_df):

    # Basic metrics
    total_deals = len(deals_df)
    total_work_orders = len(work_df)

    # Calculate revenue safely
    total_revenue = 0
    if "Billed Value in Rupees (Incl of GST.) (Masked)" in work_df.columns:
        try:
            total_revenue = (
                pd.to_numeric(
                    work_df["Billed Value in Rupees (Incl of GST.) (Masked)"],
                    errors="coerce"
                ).fillna(0).sum()
            )
        except:
            total_revenue = 0

    # Sample data preview
    deals_sample = deals_df.head(5).to_string()
    work_sample = work_df.head(5).to_string()

    prompt = f"""
You are a Business Intelligence AI assistant analyzing company operations.

Company Metrics:
Total Deals: {total_deals}
Total Work Orders: {total_work_orders}
Total Revenue (Approx): ₹{round(total_revenue,2)}

Deals Sample:
{deals_sample}

Work Orders Sample:
{work_sample}

User Question:
{question}

Provide a clear business insight.
"""

    try:

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert business intelligence analyst."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error generating AI response: {str(e)}"