# validator.py
import duckdb
import pandas as pd

# Initialize DuckDB local file connection
con = duckdb.connect("igrc_compliance.db")

# Execute schema creation
with open("schema.sql", "r") as f:
    con.execute(f.read())

print("✅ DuckDB iGRC Compliance Database & Schema Initialized.")

# --- SEED DIMENSION TABLES FIRST (Fixes Foreign Key Constraint Error) ---
print("🌱 Seeding iGRC Dimension tables...")

# Seed Policies
con.execute("""
    INSERT OR IGNORE INTO policy_dim (policy_id, framework_name, version, last_reviewed_date) VALUES
    ('POL-ISO27001', 'ISO 27001', '2022', '2026-01-15'),
    ('POL-NIST', 'NIST SP 800-53', 'Rev 5', '2026-03-22'),
    ('POL-SOX', 'SOX', 'Section 404', '2026-05-10')
""")

# Seed Risks
con.execute("""
    INSERT OR IGNORE INTO risk_dim (risk_id, risk_category, inherent_impact, inherent_likelihood, residual_risk_rating) VALUES
    ('RSK-PRIV-01', 'Data Privacy', 5, 4, 'High'),
    ('RSK-ACC-02', 'Access Control', 4, 3, 'Medium'),
    ('RSK-FIN-03', 'Financial Reporting', 4, 2, 'Low')
""")

# --- PROCESS RAW INTAKE DATA ---
raw_controls_data = {
    "control_id": ["CTRL-001", "CTRL-002", "CTRL-003", "bad_id_999"],
    "control_name": [
        "ISO27001-Access-Control",
        "NIST-MFA-Enforcement",
        "SOX-Financial-Audit",
        "Legacy-Control-X",
    ],
    "control_description": [
        "Ensure user access reviews are conducted quarterly.",
        "Enforce multi-factor authentication for all remote system access.",
        "Review journal entries exceeding $50,000 threshold.",
        "Vague text with missing framework mappings.",
    ],
    "policy_id": [
        "POL-ISO27001",
        "POL-NIST",
        "POL-SOX",
        None,
    ],
    "risk_id": ["RSK-PRIV-01", "RSK-ACC-02", "RSK-FIN-03", "RSK-ACC-02"],
}

df_raw = pd.DataFrame(raw_controls_data)

print("\n🔍 Running automated QA validation rules...")

# Rule A: Using a non-capturing group (?:) to silence the pandas regular expression warning
df_raw["naming_convention_valid"] = df_raw["control_name"].str.contains(
    r"^(?:ISO27001|NIST|SOX)-", regex=True
)

# Rule B: Check for missing critical metadata (Gaps Identification)
df_raw["is_missing_metadata"] = df_raw["policy_id"].isna()

# Separate Clean Records from Anomalies
anomalies_df = df_raw[
    (df_raw["naming_convention_valid"] == False) | (df_raw["is_missing_metadata"] == True)
]
clean_df = df_raw[
    (df_raw["naming_convention_valid"] == True) & (df_raw["is_missing_metadata"] == False)
]

# --- LOAD CLEAN DATA INTO FACT TABLE ---
if not clean_df.empty:
    con.register("clean_df_view", clean_df)
    con.execute("""
        INSERT OR REPLACE INTO controls_fact (control_id, control_name, control_description, policy_id, risk_id, naming_convention_valid, is_missing_metadata)
        SELECT control_id, control_name, control_description, policy_id, risk_id, naming_convention_valid, is_missing_metadata 
        FROM clean_df_view
    """)
    print(f"✨ Successfully loaded {len(clean_df)} valid records into DuckDB.")

# Export Anomalies Log for cross-functional stakeholders
if not anomalies_df.empty:
    anomalies_file = "data/igrc_qa_anomalies_log.csv"
    anomalies_df.to_csv(anomalies_file, index=False)
    print(f"⚠️ Flagged {len(anomalies_df)} anomalies! Log exported to: {anomalies_file}")

# Verify database state
print("\n📊 Current Validated Production-Ready Records in Database:")
print(con.execute("SELECT control_id, control_name, policy_id FROM controls_fact").df())