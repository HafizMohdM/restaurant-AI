import pandas as pd
from langchain_core.tools import tool

from .data_cleaning import get_cleaned_dataframe

@tool
def get_top_selling_items(n: int = 5):
    """Calculates the top n items based on total revenue."""
    df = get_cleaned_dataframe()
    result = df.groupby('item_name')['revenue'].sum().nlargest(n).to_dict()
    return f"The top {n} items by revenue are: {result}"

@tool
def analyze_sales_drop(day_name: str):
    """Answers 'What caused the drop in sales on [Day]?' by comparing daily vs avg performance."""
    df = get_cleaned_dataframe()
    day_avg = df[df['day_name'].str.lower() == day_name.lower()]['revenue'].mean()
    global_avg = df['revenue'].mean()
    diff = global_avg - day_avg
    return f"Sales for {day_name} average ${day_avg:,.2f}. This is ${diff:,.2f} lower than the daily average."

@tool
def ingredient_ordering_forecast(next_week_number: int):
    """Predicts ingredient needs based on previous week volumes."""
    df = get_cleaned_dataframe()
    prev_week = df[df['week'] == (next_week_number - 1)]
    if prev_week.empty: return "Insufficient historical data for forecast."
    forecast = prev_week.groupby('item_name')['quantity'].sum().to_dict()
    return f"Suggested order quantities based on last week: {forecast}"

@tool
def get_least_selling_items(n: int = 5):
    """Calculates the bottom n items based on total revenue."""
    df = get_cleaned_dataframe()
    result = df.groupby('item_name')['revenue'].sum().nsmallest(n).to_dict()
    return f"The bottom {n} items by revenue are: {result}"

@tool
def get_sales_by_day():
    """Returns total sales for each day of the week."""
    df = get_cleaned_dataframe()
    result = df.groupby('day_name')['revenue'].sum().to_dict()
    return f"Sales by day: {result}"

@tool
def get_people_details_who_managed_item(item_name: str):
    """Returns the names of managers who handled orders for a specific item."""
    df = get_cleaned_dataframe()
    # Check if item exists (case-insensitive)
    managers = df[df['item_name'].str.contains(item_name, case=False, na=False)]['manager'].unique().tolist()
    
    if not managers:
        return f"No managers found for item '{item_name}'."   
    return f"The managers who handled {item_name} orders are: {', '.join(managers)}"

@tool
def order_and_people_by_purchase_type(purchase_type: str):
    """Returns the total orders and managers for a specific purchase type."""
    df = get_cleaned_dataframe()
    
    df['purchase_type'] = df['purchase_type'].astype(str).str.strip()
    result = df[df['purchase_type'].str.lower() == purchase_type.lower()]
    unique_managers = result['manager'].unique().tolist()
    if result.empty:
        return f"No orders found for purchase type '{purchase_type}'."
    return f"Total orders for {purchase_type}: {len(result)}. Managers: {', '.join(unique_managers)}"

tools_list = [get_top_selling_items, get_least_selling_items, analyze_sales_drop, ingredient_ordering_forecast, get_sales_by_day, get_people_details_who_managed_item, order_and_people_by_purchase_type    ]