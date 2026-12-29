
# Product Line Profitability & Margin Performance Analysis
## Nassau Candy Distributor

A data analytics project focused on evaluating product-level profitability, revenue contribution, gross profit margins, and business performance using Python and an interactive Streamlit dashboard.

## 1. Project Overview

This project analyzes sales and profitability data from Nassau Candy Distributor to identify high-performing products, evaluate division-wise performance, understand cost and margin patterns, and examine revenue and profit concentration.

The objective is to transform raw business data into meaningful insights that can support better business decision-making.

## 2. Project Objectives

- Analyze overall revenue, gross profit, cost, and units sold.
- Identify the most and least profitable products.
- Compare performance across product divisions.
- Evaluate gross profit margins and cost patterns.
- Identify revenue and profit concentration using Pareto analysis.
- Develop an interactive dashboard for exploring business performance.

## 3. Dataset Overview

The original dataset contains 10,194 records and 18 columns.

After data cleaning:
- 4,130 records were retained.
- 18 columns were available.
- No missing values remained.
- No duplicate records remained.

The dataset includes information used to analyze product sales, divisions, units, costs, and gross profit.

## 4. Tools & Technologies

- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- Git & GitHub

## 5. Project Workflow

1. Data Cleaning and Preprocessing
2. Exploratory Data Analysis (EDA)
3. Product-Level Profitability Analysis
4. Division-Wise Performance Analysis
5. Cost and Margin Diagnostics
6. Revenue and Profit Concentration Analysis
7. Business Insights and Product Ranking
8. Interactive Dashboard Development

## 6. Key Business Findings

- Total revenue: **141,783.63**
- Total gross profit: **93,442.80**
- Total cost: **48,340.83**
- Total units sold: **38,654**

### Division Performance

- Chocolate contributed approximately 92.88% of total revenue and 95.06% of total gross profit.
- Chocolate recorded a gross profit margin of approximately 67.45%.
- Other recorded the lowest gross profit margin at approximately 44.84%.
- Sugar recorded a gross profit margin of approximately 66.61%.

### Product Performance

- Wonka Bar Nutty Crunch Surprise was among the leading products, generating 23,574.95 in revenue and 16,819.95 in gross profit.
- The top five products contributed approximately 80% of revenue and profit, highlighting product concentration.

## 7. Interactive Dashboard Features

The Streamlit dashboard contains six main sections:

1. **Executive Overview** – Overall business KPIs and performance trends.
2. **Product Profitability** – Product-level revenue, profit, and margin analysis.
3. **Division Performance** – Comparison of performance across divisions.
4. **Cost & Margin Diagnostics** – Cost analysis and margin evaluation.
5. **Profit Concentration** – Revenue and profit concentration using Pareto analysis.
6. **Business Insights** – Key findings and overall product performance ranking.

The dashboard also includes division and order-date filters.

## 8. Project Structure

```text
Nassau_Candy_Profitability_Analysis/
│
├── .streamlit/
├── data/
├── outputs/
├── app.py
├── clean_data.py
├── data_cleaning.py
├── eda.py
├── division_analysis.py
├── product_profitability.py
├── cost_margin_analysis.py
├── profit_concentration.py
├── profitability_visuals.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 9. How to Run the Project Locally

### Step 1: Clone the repository

```bash
git clone https://github.com/bpoojary18/Nassau_Candy_Profitability_Analysis.git
```

### Step 2: Open the project folder

```bash
cd Nassau_Candy_Profitability_Analysis
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Streamlit dashboard

```bash
streamlit run app.py
```

## 10. GitHub Repository

[View the Project on GitHub](https://github.com/bpoojary18/Nassau_Candy_Profitability_Analysis)

---

**Project:** Product Line Profitability & Margin Performance Analysis  
**Organization:** Nassau Candy Distributor  
**Domain:** Data Analytics
