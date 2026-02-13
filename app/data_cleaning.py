import pandas as pd
import os

RAW_FILE = "data/raw_restaurant_sales.csv"
CLEAN_FILE = "data/cleaned_restaurant_sales.csv"


cleaned_df = None

def get_cleaned_dataframe():
    global cleaned_df
    if cleaned_df is None:
        # Fallback if accessed before startup, mainly for local testing safety
        if os.path.exists(RAW_FILE):
             clean_data()
    return cleaned_df

def clean_data():
    global cleaned_df
    if not os.path.exists(RAW_FILE):
        raise FileNotFoundError(f"{RAW_FILE} not found. Place it in the data/ folder.")

    df = pd.read_csv(RAW_FILE, low_memory=False)
    
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    
    if 'product' in df.columns:
        df.rename(columns={'product': 'item_name'}, inplace=True)

    date_col = next((c for c in ["date", "order_date"] if c in df.columns), None)
    item_col = next((c for c in ["item", "item_name"] if c in df.columns), None)
    
    if not date_col or not item_col:
        raise ValueError(f"Required columns not found. Detected: {df.columns.tolist()}")

    df["date"] = pd.to_datetime(df[date_col], dayfirst=True, errors="coerce") # dayfirst=True for DD-MM-YYYY
    df = df.dropna(subset=["date"])

    for col in ["quantity", "price"]:
        if df[col].dtype == object:
             df[col] = df[col].astype(str).str.replace(r'[^\d.]', '', regex=True)
    
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["revenue"] = df["quantity"] * df["price"]
    
    df["day_name"] = df["date"].dt.day_name()
    df["week"] = df["date"].dt.isocalendar().week.astype(int)

    df = df.dropna(subset=["item_name", "revenue"])
    # df.to_csv(CLEAN_FILE, index=False) # Cloud environments are often read-only
    
    cleaned_df = df
    print(f"[Done] Preprocessing complete. Data ready in memory.")
    return df