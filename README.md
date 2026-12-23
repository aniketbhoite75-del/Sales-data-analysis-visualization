# Sales Data Analysis and Visualization

A runnable sales analytics portfolio project using Python, Pandas, NumPy, Matplotlib/Seaborn-compatible analysis and an interactive Streamlit + Plotly dashboard.

## Features
- Data loading, type conversion, duplicate removal and missing-value handling.
- Revenue, order count, units sold and average order value KPIs.
- Monthly revenue trend, category contribution, top products and regional performance.
- Region/category filters, optional CSV upload and filtered CSV export.

## Run (Windows PowerShell)
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```
Open http://localhost:8501. Sample dataset: `data/sales_data.csv` (500 synthetic order rows).

## Data format
Required columns: `order_id, order_date, region, product, category, quantity, unit_price, discount, sales`. Ensure you have permission to use uploaded business data and remove personal/customer identifiers.

## HR demo
1. Launch the app.
2. Explain cleaning and calculated KPIs.
3. Filter by region and category; show how charts update.
4. Explain monthly trends, category mix and product contribution.
5. Download the filtered dataset.

**Data integrity:** Included sample data is synthetic and is only for demonstrating the workflow. Do not describe the sample insights as findings from a real company.

**Author:** Aniket Bhoite · [GitHub](https://github.com/aniketbhoite75-del) · [LinkedIn](https://www.linkedin.com/in/aniket-bhoite-96k/)
