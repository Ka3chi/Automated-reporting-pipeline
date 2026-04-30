# 📊 Automated Reporting Pipeline

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue" />
  <img src="https://img.shields.io/badge/Pandas-Data%20Processing-green" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
</p>

---

## 📌 Overview

This project is a lightweight **Automated Reporting Pipeline** built in Python.  
It processes raw campaign performance data from a CSV file, calculates key marketing metrics, and generates a structured, client-ready report.

---

## 🚀 Features

- Reads raw campaign data from a CSV file
- Calculates:
  - Click-Through Rate (CTR)
  - Cost Per Click (CPC)
  - Return on Ad Spend (ROAS)
- Flags underperforming campaigns:
  - CTR < 1%
  - ROAS < 2.0
- Generates clean output report
- CLI-based configuration
- Handles edge cases (division by zero, NaN, inf)

---

## 🧠 Business Logic

CTR = Clicks / Impressions  
CPC = Cost / Clicks  
ROAS = Revenue / Cost  

Flags:
- Low CTR → CTR < 1%
- Low ROAS → ROAS < 2.0

---

## 📁 Project Structure

automated-reporting-pipeline/
├── data/
│   └── campaign.csv
├── output/
│   └── report.csv
├── report.py
├── requirements.txt
└── README.md

---

## ⚙️ Installation

pip install -r requirements.txt

---

## ▶️ Run

python report.py

Optional:
python report.py --input data/campaign.csv --output output/report.csv

---

## 🔧 CLI Options

--input           Input CSV file  
--output          Output report file  
--ctr_threshold   Default 0.01  
--roas_threshold  Default 2.0  

---

## 📊 Output Example

Campaign | CTR | CPC | ROAS | Flag  
A        | 1.2 | 4.1 | 3.0  | OK  
B        | 0.6 | 8.0 | 1.5  | Low CTR, Low ROAS  

---

## 🧩 Notes

- Safe handling for division errors
- Fully configurable thresholds
- Lightweight and dependency-minimal

---

## 👨‍💻 Author

Automated Reporting Pipeline using Python & Pandas
