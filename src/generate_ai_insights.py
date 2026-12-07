import os
import json
import pandas as pd
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file.")

# Connect to Groq
client = Groq(api_key=api_key)

# Load project data
with open("data/processed/kpis.json", "r") as file:
    kpis = json.load(file)

mode_performance = pd.read_csv(
    "data/processed/mode_performance.csv"
)

region_performance = pd.read_csv(
    "data/processed/region_performance.csv"
)

mode_anomalies = pd.read_csv(
    "data/processed/mode_anomalies.csv"
)

# Prepare a concise summary for the AI
data_summary = f"""
LOGISTICS PERFORMANCE DATA

Overall KPIs:
- Total orders: {kpis['total_orders']}
- Cancelled orders: {kpis['cancelled_orders']}
- Eligible orders: {kpis['eligible_orders']}
- Late orders: {kpis['late_orders']}
- On-time orders: {kpis['on_time_orders']}
- Late shipment rate: {kpis['late_shipment_rate']}%
- On-time shipment rate: {kpis['on_time_shipment_rate']}%
- Average delay among late orders: {kpis['average_delay_days']} days
- Average shipping duration: {kpis['average_shipping_days']} days

Shipping mode performance:
{mode_performance.to_string(index=False)}

Regional performance:
{region_performance.to_string(index=False)}

Potential operational alerts:
{mode_anomalies.to_string(index=False)}
"""

# Ask Groq to analyze the data
prompt = f"""
You are a logistics operations analyst preparing a management report.

Analyze the following logistics performance data.

{data_summary}

Write a professional management report with these sections:

1. Overall Performance
2. Shipping Mode Analysis
3. Regional Performance
4. Operational Alerts
5. Management Recommendations
6. Data Limitations

Instructions:
- Use the actual numbers provided.
- Identify the strongest and weakest shipping modes.
- Highlight unusually high late-delivery rates.
- Give practical, specific recommendations.
- Distinguish observed facts from possible explanations.
- Do not invent causes or unsupported facts.
- Do not claim that correlations prove causation.
- Keep the report concise and professional.
"""

print("Sending logistics data to Groq...")

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    temperature=0.3,
    max_tokens=1500
)

ai_insights = response.choices[0].message.content

if not ai_insights or not ai_insights.strip():
    raise ValueError("Groq returned an empty response.")

# Save AI-generated insights
os.makedirs("data/processed", exist_ok=True)

with open(
    "data/processed/ai_insights.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(ai_insights)

print("\nAI-generated insights saved successfully!")
print("\nPreview:\n")
print(ai_insights)