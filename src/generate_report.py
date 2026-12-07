import pandas as pd
import json
import html
import os
import markdown

# Create reports directory if it does not exist
os.makedirs("reports", exist_ok=True)

# Load KPI results
with open("data/processed/kpis.json", "r") as file:
    kpis = json.load(file)

# Load shipping mode performance
mode_performance = pd.read_csv(
    "data/processed/mode_performance.csv"
)

# Load regional performance
region_performance = pd.read_csv(
    "data/processed/region_performance.csv"
)

# Load detected anomalies
mode_anomalies = pd.read_csv(
    "data/processed/mode_anomalies.csv"
)

# Load AI-assisted management insights
with open(
    "data/processed/ai_insights.txt",
    "r",
    encoding="utf-8"
) as file:
    ai_insights = file.read()

# Prepare insights for HTML
# Convert Markdown insights into HTML
ai_insights_html = markdown.markdown(
    ai_insights,
    extensions=["tables", "fenced_code"]
)

# Identify best and worst shipping modes
worst_mode = mode_performance.loc[
    mode_performance["late_rate"].idxmax()
]

best_mode = mode_performance.loc[
    mode_performance["late_rate"].idxmin()
]

# Convert performance tables to HTML
mode_table = mode_performance.to_html(
    index=False,
    float_format=lambda x: f"{x:.2f}"
)

region_table = region_performance.to_html(
    index=False,
    float_format=lambda x: f"{x:.2f}"
)

anomaly_table = mode_anomalies.to_html(
    index=False,
    float_format=lambda x: f"{x:.2f}"
)

# Generate HTML report
html_report = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Logistics Operations Report</title>

    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f4f6f9;
            color: #333;
        }}

        h1 {{
            color: #1f3a5f;
        }}

        h2 {{
            color: #28527a;
            margin-top: 35px;
        }}

        .kpi-container {{
            display: flex;
            gap: 20px;
            flex-wrap: wrap;
        }}

        .kpi-card {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            min-width: 180px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.08);
        }}

        .kpi-value {{
            font-size: 24px;
            font-weight: bold;
            color: #1f6e8c;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            background: white;
            margin-top: 15px;
        }}

        th, td {{
            padding: 12px;
            border: 1px solid #ddd;
            text-align: left;
        }}

        th {{
            background-color: #1f3a5f;
            color: white;
        }}

        tr:nth-child(even) {{
            background-color: #f2f2f2;
        }}

        .alert {{
            background: #fff0f0;
            padding: 15px;
            border-left: 5px solid #d9534f;
            margin-top: 15px;
        }}

        .insights {{
            background: white;
            padding: 25px;
            border-radius: 8px;
            line-height: 1.8;
            box-shadow: 0 2px 6px rgba(0,0,0,0.08);
        }}
    </style>
</head>

<body>

    <h1>Logistics Operations Performance Report</h1>
    <p>Historical shipment performance analysis</p>

    <h2>Overall Performance</h2>

    <div class="kpi-container">

        <div class="kpi-card">
            <p>Total Orders</p>
            <div class="kpi-value">{kpis['total_orders']:,}</div>
        </div>

        <div class="kpi-card">
            <p>Late Shipment Rate</p>
            <div class="kpi-value">{kpis['late_shipment_rate']:.2f}%</div>
        </div>

        <div class="kpi-card">
            <p>On-Time Shipment Rate</p>
            <div class="kpi-value">{kpis['on_time_shipment_rate']:.2f}%</div>
        </div>

        <div class="kpi-card">
            <p>Average Delay</p>
            <div class="kpi-value">{kpis['average_delay_days']:.2f} days</div>
        </div>

    </div>

    <h2>Shipping Mode Performance</h2>
    {mode_table}

    <h2>Regional Performance</h2>
    {region_table}

    <h2>Potential Operational Alerts</h2>

    <div class="alert">
        <strong>{len(mode_anomalies)} shipping modes flagged for investigation.</strong>
        <p>These modes exceeded the late-shipment alert threshold.</p>
    </div>

    {anomaly_table}

    <h2>AI-Assisted Management Insights</h2>

    <div class="insights">
        {ai_insights_html}
    </div>

</body>
</html>
"""

# Save final HTML report
with open(
    "reports/logistics_performance_report.html",
    "w",
    encoding="utf-8"
) as file:
    file.write(html_report)

print("Logistics management report generated successfully!")
print("Report saved to reports/logistics_performance_report.html")

print("\n===== MANAGEMENT SUMMARY =====")
print(f"Overall late-shipment rate: {kpis['late_shipment_rate']}%")
print(
    f"Worst shipping mode: {worst_mode['shipping_mode']} "
    f"({worst_mode['late_rate']:.2f}% late)"
)
print(
    f"Best shipping mode: {best_mode['shipping_mode']} "
    f"({best_mode['late_rate']:.2f}% late)"
)
print(f"Shipping modes flagged: {len(mode_anomalies)}")