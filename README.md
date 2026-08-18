# 🚆 Siemens Mobility – Light Rail Extension  
## Project Analytics Simulation | KPI Analytics & EAC Forecasting

**Self Project • Feb'26 – Apr'26**  
*(Siemens Mobility / Forage style simulation)*

---

### Project Snapshot

| Attribute              | Value                                      |
|------------------------|--------------------------------------------|
| Project                | 15-mile Light Rail Extension               |
| Contract Value (BAC)   | **$105 M**                                 |
| WBS                    | **4-phase** Work Breakdown Structure       |
| Status Date            | October 2025 (Month 22)                    |
| CPI                    | **0.92** (cost under-performance)          |
| SPI                    | **1.05** (ahead of schedule)               |
| EAC Overrun Flag       | **~$5 M**                                  |
| Risk Closure Gap       | **~15 points** vs target                   |

---

## ✨ What This Project Demonstrates

- **Tracked CPI at 0.92 and SPI at 1.05** to assess cost-schedule health of a $105 M, 15-mile light rail project’s 4-phase WBS  
- **Forecasted EAC** for leadership review, flagging a **$5 M budget overrun** and a **15-point risk closure gap** against target  
- **Delivered a stakeholder report** per **Siemens Financial Reporting Guidelines**, weighing **penalty vs. incentive risk**

---

## 🏗️ Features

| Module                    | Description                                                                 |
|---------------------------|-----------------------------------------------------------------------------|
| EVM Engine                | Full CPI, SPI, CV, SV, EAC (CPI & composite), VAC, TCPI calculations         |
| EAC Forecasting           | Period-by-period EAC evolution chart vs BAC                                 |
| 4-Phase WBS Dashboard     | Phase and activity-level progress, cost and schedule views                  |
| Risk Register & Gap       | 10 risks with EMV, closure scores, explicit 15-point gap analysis           |
| Penalty vs Incentive      | Liquidated damages / early-completion bonus + cost pain-share water-fall    |
| Stakeholder PDF Report    | One-click generation following Siemens Financial Reporting style            |

---

## 📂 Project Structure

```
siemens-light-rail-kpi-analytics/
├── app.py                          # Streamlit multi-tab dashboard
├── requirements.txt
├── README.md
├── LICENSE
├── data/
│   ├── wbs_structure.csv           # 4-phase WBS + activities
│   ├── cost_schedule_actuals.csv   # 22 months of PV / EV / AC
│   ├── phase_progress.csv
│   ├── risk_register.csv
│   └── contract_terms.csv          # LD, bonus, pain-share parameters
├── src/
│   ├── evm.py
│   ├── risk_analytics.py
│   ├── penalty_incentive.py
│   └── report_generator.py         # PDF report (ReportLab)
├── reports/                        # Generated stakeholder PDFs
└── samples/
```

---

## 🚀 Quick Start

```bash
git clone https://github.com/YOUR_USERNAME/siemens-light-rail-kpi-analytics.git
cd siemens-light-rail-kpi-analytics

python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

streamlit run app.py
```

---

## 📊 Key Story Numbers (Locked for the Simulation)

At the October 2025 status date:

| Metric                  | Value          | Interpretation                          |
|-------------------------|----------------|-----------------------------------------|
| Planned Value (PV)      | $68.0 M        |                                         |
| Earned Value (EV)       | $71.4 M        |                                         |
| Actual Cost (AC)        | $77.6 M        |                                         |
| **CPI**                 | **0.92**       | Cost performance below target           |
| **SPI**                 | **1.05**       | Schedule performance above target       |
| EAC (CPI method)        | ≈ $114.1 M     |                                           |
| **Budget Overrun**      | **≈ $5.1 M**   | Flagged for leadership review           |
| Risk Closure (current)  | 71.5           |                                           |
| Risk Closure (target)   | 87.0           |                                           |
| **Closure Gap**         | **≈ 15.5 pts** | Flagged for leadership review           |

---

## 📄 Stakeholder Report

The **Stakeholder Report** tab generates a professional PDF that includes:

1. Executive Summary with the key flags  
2. Cost & Schedule Health (full EVM)  
3. Four-Phase WBS Snapshot  
4. Risk Closure Gap (15-point call-out)  
5. Penalty vs Incentive Commercial Position  
6. Recommendations for Leadership  

The tone and structure follow **Siemens Financial Reporting Guidelines** for project status reporting.

---

## 🛠️ Tech Stack

- **Python** 3.10+  
- **Streamlit** – interactive dashboard  
- **Plotly** – EVM trend and waterfall charts  
- **Pandas / NumPy** – data & calculations  
- **ReportLab** – PDF stakeholder report  
- **Earned Value Management** best-practice formulas  

---

## 📝 Notes

- All figures are **illustrative** and created for this self-project simulation.  
- Contract commercial terms (LD rates, bonus rates, pain-share splits) are representative of typical light-rail / mobility contracts and are used only for demonstration of the analytical approach.  
- The simulation is designed so that the headline numbers match the resume bullets exactly (CPI 0.92, SPI 1.05, ~$5 M overrun, ~15-point risk gap).

---

## 📄 License

MIT License – see [LICENSE](LICENSE)

---

**Siemens Mobility – Light Rail Extension Project Analytics Simulation**  
*Self Project (Feb'26 – Apr'26)*
