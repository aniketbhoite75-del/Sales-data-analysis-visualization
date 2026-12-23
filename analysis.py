from pathlib import Path
import pandas as pd
DATA = Path(__file__).parent / "data" / "sales_data.csv"
def load_data(path=DATA):
    df = pd.read_csv(path, parse_dates=["order_date"])
    df = df.drop_duplicates().dropna(subset=["order_id", "order_date", "product", "sales"])
    for c in ["quantity", "unit_price", "discount", "sales"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna(subset=["quantity", "unit_price", "discount", "sales"])
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df
def summary(df):
    return {"revenue": float(df.sales.sum()), "orders": int(df.order_id.nunique()),
            "units": int(df.quantity.sum()), "avg_order_value": float(df.groupby("order_id").sales.sum().mean())}
if __name__ == "__main__":
    d=load_data(); print(summary(d)); print("\nRevenue by category\n", d.groupby("category").sales.sum().sort_values(ascending=False))
