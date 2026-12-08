# 📊 Brazilian E-Commerce (Olist) — Sales & Customer Intelligence

[![Power BI](https://img.shields.io/badge/Power_BI-Interactive_Dashboard-F2C811?logo=powerbi&logoColor=black)](powerbi/Brazilian%20E-commerce%20Data%20Analysis.pbix)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Data Modeling](https://img.shields.io/badge/Architecture-Star_Schema_Parquet-00D4C4)](data/processed/)
[![Tests](https://img.shields.io/badge/Tests-12_Unit_%2F_25_Total-brightgreen)](tests/)

> **Executive-facing data analytics and business intelligence project analyzing ~100,000 real-world e-commerce orders from Olist Brazil.**
> Designed for rapid recruiter & stakeholder review: from raw transactional data to actionable executive dashboards.

**Quick Links:** [📊 Starter Dashboard (.pbix)](powerbi/Brazilian%20E-commerce%20Data%20Analysis.pbix) · [☁️ Full 4-Page .pbix (Google Drive)](https://drive.google.com/drive/folders/1iOYZ7cEFiwEuk6G9I05ev7sRdD0DBiFi?usp=sharing) · [💻 Production SQL](sql/analytics/) · [📓 Python Cleaning & Modeling](notebook/01_eda_and_cleaning.ipynb)

> *Note: GitHub holds a lightweight starter `.pbix` (Pages 1–2) and high-res screenshots of all 4 pages below; the complete 4-page interactive `.pbix` file is hosted on [Google Drive](https://drive.google.com/drive/folders/1iOYZ7cEFiwEuk6G9I05ev7sRdD0DBiFi?usp=sharing) since large Power BI binaries cannot be previewed in-browser.*

---

## ⚡ Executive KPI Snapshot

| Metric | Dashboard Value | Business Definition |
|---|:---:|---|
| **Total Customers** | **`95K`** | **94,990** unique customers on revenue orders |
| **Total Orders** | **`98K`** | **98,207** revenue orders (98,199 item-matched transactions) |
| **Total Sales** | **`R$ 13.49M`** | **R$ 13,494,400.74** total merchandise sales volume |
| **Average Order Value (AOV)** | **`R$ 137.41`** | Average merchandise spend per order |
| **LTM Inactive Customers** | **`21.91K`** | **21,906** customers with no purchase in the Last 12 Months |
| **% Inactive Customers** | **`23.1%`** | Customer dormancy rate across the marketplace |

---

## 📊 Interactive Power BI Dashboard (4 Pages)

### Page 1 — Executive Sales Overview
> **Core Focus:** High-level platform health, revenue trajectory, and customer activity.

![Executive Sales Overview](docs/dashboard/executive-overview.png)

- **Monthly Sales Trend:** Captures exponential platform growth across 2016–2018, peaking at **> R\$ 1.0M** during the November 2017 Black Friday surge and sustaining **R\$ 0.8M–1.0M/month** throughout 2018.
- **Customer Base Health:** Identifies that **23.1% (21.91K customers)** are inactive in the trailing twelve months, highlighting re-engagement opportunities.

---

### Page 2 — Product & Sales Analysis
> **Core Focus:** Catalog concentration, category rankings, and the Pareto distribution.

![Product & Sales Analysis](docs/dashboard/product-analysis.png)

- **Pareto Principle:** The **Top 15 product categories generate 76.3% of total revenue** (76.32% exact).
- **Top 5 Revenue Engines (39.8% of Total Sales):**
  1. `health_beauty` (**9.31%**)
  2. `watches_gifts` (**8.88%**)
  3. `bed_bath_table` (**7.68%**)
  4. `sports_leisure` (**7.26%**)
  5. `computers_accessories` (**6.70%**)
- **Category Tiers:** Visual conditional formatting segments catalog into High-Impact (🟢 >5%), Core (⚪ 3–5%), and Niche (🟡 <3%).

---

### Page 3 — Delivery Performance vs. Customer Review Score Analysis
> **Core Focus:** Quantifying the operational impact of delivery delays on customer satisfaction.

![Delivery Performance vs Customer Review Score Analysis](docs/dashboard/delivery-and-reviews.png)

- **Delays Directly Drive 1-Star Reviews:** On-time orders maintain a **4.29 / 5.0** rating. Reviews plunge to **3.20** (1–3 days late), **2.10** (4–7 days late), and **1.70** when delayed 8+ days.
- **Transit Duration by Rating:** 5-star deliveries take **10.6 days** on average, while 1-star deliveries take **21.3 days** (more than 2× longer).
- **Regional Bottlenecks:** Late delivery rates are highest in Northeastern and Northern states: **Alagoas (21.4%)**, **Maranhão (17.4%)**, **Sergipe (15.2%)**, **Piauí (13.9%)**, and **Ceará (13.8%)**.

---

### Page 4 — Customer Cohort Retention & Market Basket Analysis
> **Core Focus:** Longitudinal retention matrix and cross-category bundling opportunities.

![Cohort Retention Heatmap & Market Basket Analysis](docs/dashboard/cohort-retention-mba.png)

- **"Leaky Bucket" Reality:** Month 1 repeat retention is below **0.71% across all cohorts** (averaging ~0.45%), proving Olist is an **acquisition-driven marketplace** where Customer Acquisition Cost (CAC) must be recovered on the initial sale.
- **Cross-Sell Opportunity Finder:** Uses **Basket Support** (0.0%–1.5%) and **Basket Lift** (up to 3.0+) to uncover natural product pairings (e.g., furniture & decor, computer accessories & telephony) for automated recommendation engines.

---

## 💡 Top 4 Business Insights

1. **Repeat Buyer Unit Economics (`05_repeat_buyer_aov.sql`):**
   - **2,888 repeat buyers** generate **R\$ 890,258.50** (5.66% of GMV).
   - While repeat buyers accumulate **+91.3% higher lifetime spend** (**R\$ 308.26** vs. **R\$ 161.18**), their order-level AOV is actually lower (**R\$ 145.82** vs. **R\$ 161.18**).
2. **"The Two Brazils" Logistics Divide (`03_freight_and_delivery_delays_by_state.sql`):**
   - São Paulo (`SP`) enjoys **8.7 days** average transit and low freight (R\$ 17.33).
   - Remote northern states like Roraima (`RR`) endure **29.3 days** in transit with **R\$ 48.34** average freight (32.7% of order value).
3. **Merchant Concentration (80/20 Rule) (`04_seller_performance_and_concentration.sql`):**
   - **18 Elite Merchants (0.59%):** Generate **19.88% of all platform revenue** (~R\$ 2.68M), averaging R\$ 149,060/seller.
   - **Top 539 Merchants (17.65%):** Generate **79.99% (~80%)** of total platform revenue.
4. **Data Integrity & Edge-Case Preservation:**
   - Differentiated customer tokens (`customer_id`) from unique human individuals (`customer_unique_id`), rescuing **3,217 repeat purchases**.
   - Preserved **2,965 non-delivered operational records** and prevented revenue duplication through a dimensional Star Schema.

---

## 🛠️ Data Architecture & Tech Stack

```
Source Data (9 Raw CSVs) 
    ↳ MySQL 8.0 (3NF Normalized DB with PK/FK Constraints)
        ↳ Python / PyArrow / Pandas (Cleaning, Normalization & Parquet Pipeline)
            ↳ Star Schema (7 Columnar Parquet Tables: dim_* & fact_*)
                ↳ Power BI (DAX Measures, Date Table & 4-Page Executive Dashboard)
```

| Layer | Tools & Technologies | Key Deliverables |
|---|---|---|
| **Data Cleaning & Pipeline** | Python 3.11, Pandas, SQLAlchemy, PyArrow, `unidecode` | Automated ingestion, UTF-8 normalization, automated `pytest` suite (`12` unit + `13` DB tests) |
| **Relational & SQL Layer** | MySQL 8.0, CTEs, Window Functions (`LAG`, `ROW_NUMBER`, `SUM OVER`) | 3 Production Views (`sql/views/`), 5 Advanced Analytical Scripts (`sql/analytics/`) |
| **Dimensional Modeling** | Star Schema (Parquet) | 5 Dimension tables (`dim_*`), 2 Fact tables (`fact_*`) |
| **Business Intelligence** | Power BI Desktop, DAX | 4 interactive pages, dedicated Calendar dimension, Pareto & Basket Lift analytics |

---

## 📁 Repository Structure

```
├── data/
│   ├── raw/                                 # Original Kaggle source CSVs
│   └── processed/                           # 7 Star Schema Parquet files (dim_* & fact_*)
├── docs/
│   ├── dashboard/                           # High-res Power BI screenshots (4 pages)
│   └── diagrams/databaseschema.png          # Relational Entity-Relationship Diagram (ERD)
├── notebook/
│   └── 01_eda_and_cleaning.ipynb            # Exploratory data analysis & pipeline notebook
├── powerbi/
│   └── Brazilian E-commerce Data Analysis.pbix  # Full 4-page interactive dashboard file
├── sql/
│   ├── ddl/01_schema.sql                    # 3NF relational database schema DDL
│   ├── views/                               # Fulfillment, RFM, and Master Sales Views
│   └── analytics/                           # MoM growth, Cohort retention, Logistics, Pareto, AOV
├── src/e_commerce_sales_analysis/           # Reusable Python cleaning & database package
├── tests/                                   # Automated test suite (pytest)
└── README.md
```

---

## 🚀 Quick Start

```bash
# 1. Clone repository
git clone https://github.com/ShaikhHamza104/brazilian-ecommerce-analytics.git
cd brazilian-ecommerce-analytics

# 2. Install dependencies via uv (or pip)
uv sync

# 3. Run automated tests
uv run pytest -v tests
```

- **Open Dashboard:** Download the full 4-page interactive `.pbix` from [Google Drive](https://drive.google.com/drive/folders/1iOYZ7cEFiwEuk6G9I05ev7sRdD0DBiFi?usp=sharing) or open the starter file [`powerbi/Brazilian E-commerce Data Analysis.pbix`](powerbi/Brazilian%20E-commerce%20Data%20Analysis.pbix) in Power BI Desktop.

---

## 👤 Author & Acknowledgments

- **Author:** Mohd Hamza Shaikh ([Email](mailto:kmohdhamza10@gmail.com) · [GitHub Profile](https://github.com/ShaikhHamza104))
- **Role:** Data Analyst / Business Intelligence Analyst
- **Curriculum & Mentorship:** Inspired by **Nitish Singh** & **CampusX (DAMP 1.0)** — expanded into a modular enterprise analytics platform.
- **Dataset:** [Olist Brazilian E-Commerce Public Dataset (Kaggle)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
