# 🛡️ SentinelAI

> **AI-Powered Behavioral Threat Detection Platform**

SentinelAI is an AI-driven cybersecurity platform that detects anomalous user behavior inside an organization. Instead of relying solely on predefined security rules, SentinelAI learns normal user behavior and identifies suspicious activities using machine learning.

It provides an interactive Security Operations Center (SOC) dashboard, explainable AI, incident reports, and REST APIs for monitoring organizational security.

---

## 🚀 Features

- 🤖 AI-Based Behavioral Anomaly Detection
- 🔍 Explainable AI (Why an attack was flagged)
- 📊 Interactive SOC Dashboard
- 🌍 Attack Distribution Analysis
- 👤 User Investigation Panel
- 📄 Automated Incident Report Generator
- 📈 AI Risk Score Gauge
- 🚨 Threat Level Detection
- ⚡ FastAPI REST Backend
- 📥 Downloadable Incident Reports

---

## 🛡️ Threats Detected

SentinelAI can detect behavioral anomalies including:

- Impossible Travel
- Brute Force Attacks
- Credential Stuffing
- Device Spoofing
- Lateral Movement

---

# 🏗️ Project Architecture

```
                    SentinelAI

             Streamlit Dashboard
                     │
              REST API Requests
                     │
              FastAPI Backend
        ┌──────────┬──────────┐
        │          │          │
        ▼          ▼          ▼
 AI Detection   Explain AI   Reports
        │
        ▼
 Isolation Forest Model
        │
        ▼
 Synthetic Security Logs
```

---

# 📂 Project Structure

```
SentinelAI/

│── frontend/
│     └── dashboard.py

│── backend/
│     └── app.py

│── ai/
│     ├── train.py
│     ├── detect.py
│     ├── explain.py
│     └── data_generator.py

│── cyber_logs.csv
│── model.pkl
│── encoders.pkl
│── requirements.txt
│── README.md
```

---

# ⚙️ Tech Stack

### Frontend

- Streamlit
- Plotly

### Backend

- FastAPI
- Uvicorn

### AI / Machine Learning

- Scikit-learn
- Isolation Forest

### Data Processing

- Pandas
- NumPy

### Dataset

- Synthetic Organizational Security Logs

---

# 🧠 AI Workflow

```
Synthetic Logs

        │

        ▼

Feature Engineering

        │

        ▼

Isolation Forest Model

        │

        ▼

Anomaly Detection

        │

        ▼

Explainable AI

        │

        ▼

Incident Report Generation
```

---

# 📊 Dashboard Modules

- Security Overview
- KPI Cards
- Threat Level Indicator
- AI Risk Gauge
- Country-wise Attack Distribution
- Department-wise Attack Distribution
- Device Analysis
- User Investigation
- AI Explanation Panel
- Incident Report Generator

---
# Dashboard

![Dashboard](screenshots/dashboard.png)
![Dashboard](screenshots/dashboard filter.png)

# AI Explanation

![Explanation](screenshots/ai explanation.png)

# Risk Score

![Score](frontend/screenshots/risk.png)
![Score](frontend/screenshots/risk distribution.png)

# Search
![Search](screenshots/users.png)
![Explanation](screenshots/timeline&usre alerts.png)

# 🔌 REST API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/dashboard` | Dashboard metrics |
| GET | `/logs` | Complete security logs |
| GET | `/alerts` | Latest security alerts |
| GET | `/user/{user_id}` | User investigation |
| GET | `/explain/{index}` | AI explanation |

---

# ▶️ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/SentinelAI.git

cd SentinelAI
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Train AI Model

```bash
python ai/train.py
```

---

## Start Backend

```bash
uvicorn backend.app:app --reload
```

Backend:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

## Start Dashboard

```bash
streamlit run frontend/dashboard.py
```

---

# 📈 Future Scope

- Real-time log streaming
- SIEM integration
- Microsoft Sentinel integration
- Splunk integration
- AWS CloudTrail support
- Azure AD Logs
- Email & Slack alerts
- User Risk Profiling
- Role-Based Access Control (RBAC)
- Multi-Organization Support

---

# 🎯 Use Cases

- Enterprise Security Monitoring
- Insider Threat Detection
- Security Operations Center (SOC)
- Incident Response
- Behavioral Analytics
- Compliance Monitoring

---

# 👨‍💻 Developed By

**Bhavya Singh**

B.Tech Artificial Intelligence & Machine Learning

VIT Bhopal University

---

# 📜 License

This project is developed for educational and hackathon purposes.