# metrics.py
import duckdb

# Connect to the existing local iGRC database
con = duckdb.connect("igrc_compliance.db")

print("📊 Generating Executive iGRC Telemetry Report...\n")

# Metric 1: Data Completeness & Health Score
health_query = """
    SELECT 
        COUNT(*) as total_controls,
        SUM(CASE WHEN naming_convention_valid = TRUE THEN 1 ELSE 0 END) as valid_names,
        ROUND((SUM(CASE WHEN naming_convention_valid = TRUE THEN 1 ELSE 0 END)::FLOAT / COUNT(*)) * 100, 1) as data_quality_score
    FROM controls_fact;
"""
print("--- 📈 DATA INTEGRITY SCORECARD ---")
print(con.execute(health_query).df().to_string(index=False))

# Metric 2: Risk Profile Distribution (Joining Fact and Dimension Tables)
risk_query = """
    SELECT 
        r.risk_category,
        r.residual_risk_rating,
        COUNT(c.control_id) as mitigated_controls_count
    FROM controls_fact c
    JOIN risk_dim r ON c.risk_id = r.risk_id
    GROUP BY r.risk_category, r.residual_risk_rating
    ORDER BY mitigated_controls_count DESC;
"""
print("\n--- 🛡️ RISK MITIGATION PROFILE ---")
print(con.execute(risk_query).df().to_string(index=False))