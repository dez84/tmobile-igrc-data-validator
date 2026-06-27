# Integrated GRC (iGRC) Data Validation Engine

An automated, local data quality assurance and governance pipeline designed to enforce structural integrity, validate data lineage, and generate compliance telemetry metrics for enterprise Governance, Risk, and Compliance (GRC) frameworks (e.g., ISO 27001, NIST SP 800-53, SOX).

This project simulates a high-throughput raw intake file from cross-functional business units, implements strict automated QA validation rules, captures anomalies for stakeholders, and provisions production-ready records into a local analytics star schema using **DuckDB**.

---

## 🚀 Business Value & Core Features

*   **Zero-Tolerance Data Quality Assurance:** Programmatically blocks structural metadata gaps and naming convention anomalies before data reaches core systems (like ServiceNow IRM).
*   **Fact-Checking Control Foundations:** Enforces strict referential integrity constraints, mapping operational controls directly back to authoritative frameworks and underlying enterprise risks.
*   **Executive Compliance Telemetry:** Provides embedded SQL analytics to calculate real-time data completeness metrics and track risk mitigation distributions for executive dashboards.

---

## 🛠️ Technical Stack

*   **Database Engine:** DuckDB (In-process analytical database optimized for lightning-fast local star schema validation)
*   **Data Processing:** Python 3, Pandas (Data ingestion, regex-driven pattern matching, error logging)
*   **Environment:** WSL2 (Ubuntu), VS Code, Git

---

## 📂 Project Architecture

```text
tmobile_igrc_validator/
├── data/
│   └── igrc_qa_anomalies_log.csv   # Automatically generated log of failed records
├── schema.sql                      # DDL for Policy, Risk, and Controls Fact star schema
├── validator.py                    # Automated ingestion, QA rules, and DB load pipeline
├── metrics.py                      # SQL telemetry aggregation for executive scorecards
├── .gitignore                      # Environment and local DB protection rules
└── README.md                       # Documentation

1. The Relational Schema (schema.sql)
Models standard enterprise GRC architecture with strict foreign key constraints:

policy_dim: Tracks authoritative frameworks (e.g., ISO 27001:2022, NIST Rev 5).

risk_dim: Stores corporate risk categorization, inherent impacts, and residual risk ratings.

controls_fact: Stores validated control implementations mapping back to policies and risks.

2. Pipeline Execution & Automated QA (validator.py)
Ingests raw compliance data and runs targeted validation checks:

Rule A: Uses regular expressions to verify strict framework prefix naming conventions.

Rule B: Identifies critical missing metadata (e.g., unmapped policies or missing risk associations).

Isolation Logic: Splits data streams cleanly. Valid records are pushed to production; anomalies are captured into a dedicated stakeholder review sheet.

3. Downstream Scorecard Analytics (metrics.py)
Aggregates production state statistics to calculate:

Data Quality Scores: System-wide data completeness percentage tracking.

Risk Profile Distributions: Relational analytical joins mapping mitigated control counts across categorical residual impact profiles.

⚙️ How to Run Locally
Prerequisites
Ensure you are inside your Python virtual environment within WSL2:

Bash
source venv/bin/activate
pip install duckdb pandas
Run Ingestion & Validation
Execute the pipeline to seed the database, run the QA rules, and isolate anomalies:

Bash
python3 validator.py
Run Telemetry Reports
Generate database metrics for downstream analytical layers:

Bash
python3 metrics.py
📊 Sample Pipeline Outputs
Data Quality Scorecard
Plaintext
total_controls  valid_names  data_quality_score
             3          3.0               100.0
Risk Mitigation Profile
Plaintext
      risk_category residual_risk_rating  mitigated_controls_count
Financial Reporting                  Low                         1
       Data Privacy                 High                         1
     Access Control               Medium                         1

    Markdown
---

## 📊 Executive Reporting Dashboard

This project includes a local analytical data application built with **Streamlit**. It queries the validated relational `igrc_compliance.db` DuckDB instance to deliver real-time enterprise metrics, data quality scores, and control tracking.

### How to Run the Dashboard

1. **Activate your environment and install dependencies:**
   ```bash
   pip install streamlit pandas duckdb
Launch the web application:

Bash
streamlit run dashboard.py
Access the interface:

Open your browser and navigate to http://localhost:8501 to view live telemetry reporting, framework distribution charts, and the consolidated control registry.
[iGRC Compliance Dashboard.pdf](https://github.com/user-attachments/files/29400265/iGRC.Compliance.Dashboard.pdf)

