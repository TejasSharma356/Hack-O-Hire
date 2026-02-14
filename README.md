# Hack-O-Hire
# 🛡️ Autonomous Cyber Incident Response System (Offline SOC Engine)

## 📌 Project Overview

This project builds an AI-powered autonomous cyber incident response system designed for banking environments.

The system:

- Ingests security alerts (SIEM, EDR, Firewall logs)
- Performs behavioral analytics (UEBA-lite)
- Detects anomalies using ML (PyOD)
- Correlates alerts across systems into incidents
- Ranks incidents using a fidelity scoring model
- Generates deterministic incident response playbooks
- Runs fully offline (no external API calls)

Goal:
Reduce MTTD (Mean Time To Detect) and MTTR (Mean Time To Respond) while minimizing analyst fatigue.

---

# 🏗️ System Architecture

Log Sources (SIEM / EDR / Firewall)
        ↓
Ingestion & Normalization
        ↓
Feature Engineering (UEBA)
        ↓
Anomaly Detection (PyOD)
        ↓
Correlation Engine
        ↓
Fidelity Scoring Engine
        ↓
Playbook Generator
        ↓
FastAPI Dashboard

---

# 📁 Project Structure

cyber-incident-response/
│
├── data_pipeline/
│   ├── log_generator.py
│   ├── parser.py
│   └── normalizer.py
│
├── feature_engineering/
│   ├── feature_builder.py
│   └── time_window_features.py
│
├── risk_engine/
│   ├── anomaly_model.py
│   ├── risk_scoring.py
│   └── fidelity_score.py
│
├── correlation_engine/
│   ├── incident_builder.py
│   └── clustering_logic.py
│
├── playbook_engine/
│   ├── playbook_templates.py
│   └── llm_formatter.py
│
├── api/
│   ├── main.py
│   └── routes.py
│
├── data/
│   ├── raw_logs/
│   └── processed_logs/
│
├── requirements.txt
└── README.md

---

# 👥 Team Responsibilities (5 Members)

## 1️⃣ Log & Data Engineer
Folder: data_pipeline/

Responsibilities:
- Create synthetic SIEM / EDR / Firewall logs
- Build parsers
- Normalize logs into unified schema:

{
  "timestamp": "",
  "user": "",
  "device": "",
  "ip": "",
  "event_type": "",
  "severity": "",
  "source": ""
}

Deliverable:
Clean structured logs ready for feature engineering.

---

## 2️⃣ Feature Engineering (UEBA)
Folder: feature_engineering/

Responsibilities:
- Create per-user/device features:
  - Failed login count (rolling window)
  - Unique IP count
  - Data transfer spikes
  - After-hours login flag
  - Process anomaly frequency
- Optional time-series features

Deliverable:
Feature matrix ready for anomaly detection.

---

## 3️⃣ Anomaly Detection + Risk Scoring
Folder: risk_engine/

Responsibilities:
- Implement PyOD model (IsolationForest / LOF)
- Generate anomaly scores
- Convert to 0–100 behavior risk score
- Build Fidelity Scoring formula:

Fidelity Score =
0.4 × anomaly_score +
0.3 × severity_weight +
0.2 × cross_system_trigger +
0.1 × asset_criticality

Deliverable:
Ranked incidents by risk score.

---

## 4️⃣ Correlation + Incident Engine
Folder: correlation_engine/

Responsibilities:
- Merge alerts into incidents based on:
  - Same user + time window
  - Same IP across systems
  - Multi-system trigger
- Generate unique Incident IDs
- Link alerts under one incident

Deliverable:
Incident list with grouped alerts.

---

## 5️⃣ API + Playbook + UI Engineer
Folders: api/ and playbook_engine/

Responsibilities:
- Build deterministic response templates
- Optional local LLM (Ollama) for formatting
- Build FastAPI endpoints:
  - /upload_logs
  - /incidents
  - /incident/{id}
- Display:
  - Risk score breakdown
  - Correlated alerts
  - Generated playbook

Deliverable:
Working end-to-end system.

---

# 🔐 Design Principles

- Fully offline processing
- Deterministic decision logic
- Minimal LLM dependency
- Explainable scoring
- Modular architecture
- Reusable components

---

# 🚫 What We Are NOT Building

- A chatbot
- A cloud-based solution
- A pure LLM wrapper
- A random anomaly detector without scoring logic

---

# 🧪 Development Workflow

1. Each member works in their module folder.
2. Use Git branches:
   - feature/anomaly
   - feature/correlation
   - etc.
3. Merge only after testing.
4. Weekly integration of modules.

---

# 🎤 Demo Flow

1. Upload logs
2. Show baseline behavior
3. Inject malicious event
4. System detects anomaly
5. Correlates alerts → 1 incident
6. Displays ranked fidelity score
7. Generates structured response playbook

---

# 🏁 Success Criteria

- Alerts are grouped into incidents
- Incidents ranked by risk
- Deterministic playbook generation
- Fully offline operation
- Clear explainability panel
