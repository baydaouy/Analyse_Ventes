# Sales Data Analysis with Python

A Python-based data analysis project focused on exploring e-commerce sales data, calculating business KPIs, and analyzing revenue performance across different business dimensions.

## 1. Project Overview

**Analyse_Ventes** is a sales data analysis project developed using Python and Pandas.

The project uses a synthetic e-commerce dataset representing sales transactions in Morocco. It covers the generation of sales data, calculation of commercial performance indicators, monthly revenue analysis, and regional and product-level revenue analysis.

The objective is to demonstrate practical data analysis skills through a structured Python workflow, from dataset generation to analytical reporting and data export.

## 2. Business Problem

Businesses need to understand their sales performance to evaluate commercial results and identify the factors influencing revenue.

Without structured analysis, it becomes difficult to:

- Monitor overall sales performance.
- Track revenue evolution over time.
- Identify the best-performing regions.
- Compare product and category performance.
- Evaluate sales performance across different brands.

This project addresses these analytical needs through Python-based data processing and KPI calculations.

## 3. Project Objectives

The main objectives are to:

- Generate a structured synthetic e-commerce sales dataset.
- Load and manipulate sales data using Pandas.
- Calculate key commercial performance indicators.
- Analyze monthly revenue and its growth rate.
- Compare revenue across geographical and product dimensions.
- Identify the region generating the highest revenue.
- Export analytical results into Excel and CSV formats.

## 4. Dataset Description

**Source file:** `data/ventes.csv`

The dataset is synthetically generated using Python. It contains 20 sales transactions covering the year 2025.

| Attribute | Description |
|---|---|
| Number of records | 20 |
| Number of columns | 29 |
| Country | Morocco |
| Time period | January–December 2025 |
| Data format | CSV |
| Data origin | Python-generated synthetic data |

### Dataset Structure

The dataset contains the following business dimensions:

| Category | Columns |
|---|---|
| Orders | `order_id`, `order_date`, `order_status` |
| Customers | `customer_id`, `customer_name`, `email`, `age`, `gender`, `customer_segment` |
| Geography | `city`, `region`, `country` |
| Products | `product_id`, `product_name`, `category`, `brand` |
| Sales | `quantity`, `unit_price`, `discount`, `revenue`, `unit_cost`, `profit` |
| Payments | `payment_method`, `payment_status` |
| Shipping | `shipping_method`, `shipping_cost` |
| Marketing | `marketing_channel`, `campaign`, `device` |

**Note:** The dataset is synthetic and intended for educational and analytical demonstration purposes. It does not represent actual business transactions.

## 5. Project Architecture

```text
Analyse_Ventes/
│
├── data/
│   └── ventes.csv
│
├── scripts/
│   ├── generer_dataset.py
│   ├── nettoyage.py
│   ├── kpi_commerciaux.py
│   └── analyse_regionale.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

### File Description

| File | Responsibility |
|---|---|
| `generer_dataset.py` | Generates the synthetic sales dataset. |
| `nettoyage.py` | Initial script for data quality and cleaning activities. |
| `kpi_commerciaux.py` | Calculates commercial KPIs and performs dimensional analysis. |
| `analyse_regionale.py` | Analyzes revenue by region and identifies the highest-performing region. |
| `ventes.csv` | Source sales dataset. |
| `.gitignore` | Excludes the generated `output/` directory from Git tracking. |
| `requirements.txt` | Dependency file, currently empty. |

## 6. Technologies & Libraries

The project uses the following technologies:

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation, aggregation, and analysis |
| Random | Reproducible random data generation |
| Datetime | Date generation and manipulation |
| Pathlib | File and directory management |
| OpenPyXL | Excel workbook export through Pandas |

## 7. Data Cleaning & Preparation

The project currently includes a `nettoyage.py` script, but a complete data cleaning pipeline has not yet been implemented.

The script currently contains introductory print statements related to data cleaning and data quality verification.

The existing data preparation operations are implemented in the other scripts:

- Dataset generation and DataFrame construction.
- Date conversion using `pd.to_datetime()`.
- Grouping and aggregation using Pandas.
- Sorting analytical results.
- Preparation of structured DataFrames for export.

**Important:** Missing-value treatment, duplicate removal, outlier detection, and systematic data validation are not currently implemented.

## 8. Analytical Dimensions

The project analyzes sales revenue across four main business dimensions.

| Dimension | Analytical Focus |
|---|---|
| Region | Revenue performance by geographical region |
| Product Category | Revenue distribution across product categories |
| Product | Revenue generated by individual products |
| Brand | Revenue performance by brand |

### Time-Based Analysis

Monthly revenue is calculated by grouping transactions according to their order dates.

The project also calculates monthly revenue growth using Pandas `pct_change()`.

## 9. Key Performance Indicators (KPIs)

The project currently implements five global commercial KPIs.

| KPI | Description | Calculation |
|---|---|---|
| Total Revenue | Total sales revenue | Sum of `revenue` |
| Total Orders | Number of distinct orders | Unique count of `order_id` |
| Total Quantity Sold | Total units sold | Sum of `quantity` |
| Average Order Value (AOV) | Average revenue per order | Total Revenue / Total Orders |
| Average Selling Price (ASP) | Average revenue per unit sold | Total Revenue / Total Quantity Sold |

### Additional Performance Analysis

**Monthly Revenue Growth**

Measures the percentage change in revenue between consecutive periods represented in the monthly revenue series.

Formula:

```text
Revenue Growth (%) =
((Current Revenue - Previous Revenue) / Previous Revenue) * 100
```

**Revenue by Business Dimension**

Revenue is aggregated and ranked by:

- Region
- Product category
- Product name
- Brand

## 10. Installation & Requirements

### Prerequisites

- Python 3.9 or later recommended.
- Git.
- pip.

### Clone the Repository

```bash
git clone https://github.com/baydaouy/Analyse_Ventes.git
```

Navigate to the project directory:

```bash
cd Analyse_Ventes
```

### Install Dependencies

The current `requirements.txt` file is empty.

Install the libraries required by the existing scripts:

```bash
pip install pandas openpyxl
```

## 11. How to Run

Execute the scripts from the project root directory.

### Step 1 — Generate the Dataset

```bash
python scripts/generer_dataset.py
```

This script generates 20 synthetic sales transactions and exports the dataset to:

```text
data/ventes.csv
```

### Step 2 — Calculate Commercial KPIs

```bash
python scripts/kpi_commerciaux.py
```

This script calculates global commercial KPIs, monthly revenue growth, and revenue distribution across business dimensions.

The results are exported to:

```text
output/KPI_Commerciaux.xlsx
```

### Step 3 — Perform Regional Analysis

```bash
python scripts/analyse_regionale.py
```

This script calculates revenue by region, identifies the highest-performing region, and exports the results.

```text
output/chiffre_affaires_par_region.csv
```

**Execution order:** Generate the dataset before running the analytical scripts if the source file does not already exist.

## 12. Outputs & Deliverables

The project generates two analytical deliverables.

| Output File | Format | Description |
|---|---|---|
| `KPI_Commerciaux.xlsx` | Excel | Global KPIs, monthly revenue growth, and revenue analysis by region, category, product, and brand. |
| `chiffre_affaires_par_region.csv` | CSV | Regional revenue ranking and aggregated revenue values. |

### Excel Workbook Structure

`KPI_Commerciaux.xlsx` contains six worksheets:

| Worksheet | Content |
|---|---|
| `KPI_Globaux` | Global commercial KPIs |
| `Revenue_Growth` | Monthly revenue growth |
| `Revenue_Region` | Revenue by region |
| `Revenue_Category` | Revenue by category |
| `Revenue_Product` | Revenue by product |
| `Revenue_Brand` | Revenue by brand |

Generated output files are stored in the `output/` directory, which is excluded from Git tracking through `.gitignore`.

## 13. Future Improvements

Potential improvements for future versions include:

- Implementing a complete data cleaning pipeline.
- Adding missing-value and duplicate detection.
- Performing data quality validation and anomaly detection.
- Expanding the KPI library with profit margin and profitability indicators.
- Improving monthly time-series analysis.
- Adding visualizations using Matplotlib and Seaborn.
- Integrating additional marketing performance metrics.
- Increasing dataset size and complexity.
- Creating a main execution script to automate the complete workflow.
- Adding automated tests.
- Developing an interactive Power BI dashboard.

These improvements are proposed extensions and are not part of the current implementation.

## 14. Author

**Ali Baydaouy**

GitHub: [@baydaouy](https://github.com/baydaouy)

---

*This project is part of a practical Data Analytics portfolio, demonstrating Python-based data generation, manipulation, business KPI calculations, and analytical reporting.*
