# Azure AIOps & Intelligent Cloud Operations

[![AIOps](https://img.shields.io/badge/AIOps-Anomaly%20Detection-A78BFA?style=for-the-badge&logo=python&logoColor=white)](https://github.com/raveeshanagh0820/azure-aiops-intelligent-ops)
[![Azure Monitor](https://img.shields.io/badge/Azure-Monitor%20%26%20Log%20Analytics-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)](https://github.com/raveeshanagh0820/azure-aiops-intelligent-ops)

> Python-based anomaly detection, predictive CPU/memory/disk monitoring, intelligent log analysis, automated incident correlation, alert noise reduction, and AI-assisted RCA recommendations.

---

## Architecture Overview

```mermaid
flowchart LR
    AZM["Azure Monitor & Log Analytics (KQL)"] --> ING["Telemetry Ingestion"]
    ING --> ANOM["Python Z-Score / Predictive Anomaly Detector"]
    ANOM --> CORR["Alert Noise Reduction & Incident Correlator"]
    CORR --> RCA["AI-Assisted RCA & Remediation Engine"]
    RCA --> DASH["Operational Intelligence Dashboard"]
```

---

## Repository Structure

```text
azure-aiops-intelligent-ops/
├── .gitignore
├── README.md
├── requirements.txt
├── config/
│   └── azure_monitor_queries.kql
└── src/
    ├── anomaly_detector.py
    └── log_correlator.py
```

---

## Quick Start

```bash
pip install -r requirements.txt
python src/anomaly_detector.py
python src/log_correlator.py
```
