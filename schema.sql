-- schema.sql

-- 1. Policy Dimension: Authoritative compliance frameworks
CREATE TABLE policy_dim (
    policy_id VARCHAR PRIMARY KEY,
    framework_name VARCHAR NOT NULL, -- e.g., 'ISO 27001', 'NIST SP 800-53', 'SOX'
    version VARCHAR NOT NULL,
    last_reviewed_date DATE
);

-- 2. Risk Dimension: Enterprise risks and impact ratings
CREATE TABLE risk_dim (
    risk_id VARCHAR PRIMARY KEY,
    risk_category VARCHAR NOT NULL, -- e.g., 'Data Privacy', 'Access Control'
    inherent_impact INTEGER CHECK (inherent_impact BETWEEN 1 AND 5),
    inherent_likelihood INTEGER CHECK (inherent_likelihood BETWEEN 1 AND 5),
    residual_risk_rating VARCHAR -- e.g., 'High', 'Medium', 'Low'
);

-- 3. Controls Fact Table: The central repository tying everything together
CREATE TABLE controls_fact (
    control_id VARCHAR PRIMARY KEY,
    control_name VARCHAR NOT NULL,
    control_description TEXT,
    policy_id VARCHAR,
    risk_id VARCHAR,
    naming_convention_valid BOOLEAN DEFAULT TRUE,
    is_missing_metadata BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (policy_id) REFERENCES policy_dim(policy_id),
    FOREIGN KEY (risk_id) REFERENCES risk_dim(risk_id)
);