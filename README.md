# AI-Powered Logistics Operations Monitoring & Reporting System

An end-to-end data analytics project that transforms raw supply chain data into actionable logistics insights using Python, data analytics, anomaly detection, and Large Language Models (LLMs).

## Project Overview

This project simulates a logistics operations intelligence system designed to monitor shipment performance, identify operational issues, and generate AI-assisted management insights.

The system processes shipment data, calculates key performance indicators (KPIs), detects underperforming shipping modes, and generates an interactive-ready HTML management report with AI-generated recommendations.

**Business objective:** Help logistics managers monitor delivery performance, identify operational bottlenecks, and support data-driven decisions.

## Key Features

- Data cleaning and preprocessing using Python and Pandas.
- Shipment-level data aggregation from order-item records.
- Automated logistics KPI calculations.
- Delivery delay analysis and operational anomaly detection.
- AI-powered insights using Groq API and GPT-OSS 20B.
- Automated HTML management report generation.
- End-to-end pipeline execution through a single command.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and automation |
| Pandas | Data cleaning and analysis |
| Groq API | LLM inference |
| GPT-OSS 20B | AI-generated operational insights |
| Markdown | Formatting AI-generated reports |
| HTML/CSS | Management report presentation |
| Git & GitHub | Version control and project hosting |

## Project Architecture

```text
Raw Supply Chain Dataset
          |
          v
   Data Cleaning
          |
          v
 Shipment Aggregation
          |
          v
    KPI Calculation
          |
          v
  Anomaly Detection
          |
          v
   AI Insights (Groq)
          |
          v
  HTML Report Generation
          |
          v
  Management Reporting
```

## Key Business Metrics

The analysis produced the following results:

| KPI | Result |
|---|---:|
| Total Orders | 65,752 |
| Cancelled Orders | 2,855 |
| Eligible Orders | 62,897 |
| Late Orders | 36,048 |
| On-Time Orders | 26,849 |
| Late Shipment Rate | 57.31% |
| On-Time Shipment Rate | 42.69% |
| Average Delay (Late Orders) | 1.62 days |
| Average Shipping Duration | 3.50 days |

*Delivery performance excludes cancelled orders. Early shipments are classified as on-time.*

## Operational Analysis & Anomaly Detection

The project evaluates shipment performance across shipping modes and destination regions.

A business-defined alert threshold is used to flag shipping modes whose late shipment rate exceeds the overall late shipment rate by more than 10 percentage points.

This helps highlight areas requiring further operational investigation.

The threshold is a monitoring rule, not proof of a statistical anomaly or its underlying cause.

## AI-Powered Insights

The project integrates the Groq API with the GPT-OSS 20B language model to generate management-oriented operational insights.

The AI component:

- Interprets calculated logistics KPIs.
- Summarizes shipping mode performance.
- Highlights operational alerts.
- Identifies areas requiring further investigation.
- Generates recommendations based on the available metrics.

Only aggregated operational data is sent to the AI service. Customer-identifying information is excluded.

## Report Screenshots

### 1. Overall Performance

![Overall Logistics Performance](reports/screenshots/01_overview.png.png)

### 2. Shipping and Regional Performance

![Performance Analysis](reports/screenshots/02_performance_analysis.png.png)

### 3. AI-Generated Management Insights

![AI Insights 1](reports/screenshots/03_ai_insights1.png.png)

![AI Insights 2](reports/screenshots/03_ai_insights2.png.png)

![AI Insights 3](reports/screenshots/03_ai_insights3.png.png)

## Project Structure

```text
ai-powered-logistics-intelligence/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── reports/
│   ├── screenshots/
│   └── logistics_performance_report.html
│
├── src/
│   ├── clean_data.py
│   ├── create_shipments.py
│   ├── calculate_kpis.py
│   ├── save_kpis.py
│   ├── detect_anomalies.py
│   ├── generate_ai_insights.py
│   ├── generate_report.py
│   ├── run_pipeline.py
│   └── test_groq.py
│
└── .gitignore
```

## Installation & Execution

### 1. Clone the repository

```bash
git clone https://github.com/rahmathafeefa989/ai-powered-logistics-intelligence.git
cd ai-powered-logistics-intelligence
```

### 2. Install dependencies

```bash
pip install pandas python-dotenv groq Markdown
```

### 3. Prepare the dataset

Obtain the DataCo supply chain dataset from its original authorized source and place the CSV file here:

```text
data/raw/dataco_shipments.csv
```

The raw dataset is not included in this repository.

### 4. Configure the Groq API

Create an API key through [Groq Console](https://console.groq.com/keys).

Create a `.env` file in the project root:

```text
GROQ_API_KEY=your_groq_api_key
```

Never commit your `.env` file or share your API key.

### 5. Run the complete pipeline

```bash
python src/run_pipeline.py
```

The pipeline automatically executes the data cleaning, aggregation, KPI calculation, anomaly detection, AI insight generation, and HTML report generation steps.

The generated report will be available at:

```text
reports/logistics_performance_report.html
```

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Building an end-to-end data analytics pipeline.
- Transforming transactional data into business-level insights.
- Designing and calculating operational KPIs.
- Applying business rules for anomaly detection.
- Integrating an LLM API into an analytical workflow.
- Automating reporting processes.
- Using Git and GitHub for project version control.

## Limitations

- The project uses historical supply chain data covering 2015–2018.
- The analysis is a portfolio case study, not a live logistics monitoring system.
- The anomaly threshold is business-defined and may require adjustment for different operational contexts.
- AI-generated recommendations require human review before operational implementation.

## Author

**Rahmath Afeefa**

Aspiring Data Analyst | Python | SQL | Power BI | Data Analytics

[GitHub Profile](https://github.com/rahmathafeefa989)
