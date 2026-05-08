import pandas as pd

def clean_sales_data(df):
    """
    Cleans Shopify sales data for ingestion into the Silver layer.
    
    Operations:
    1. Removes records where customer_id is missing (Critical for relational integrity).
    2. Fills missing sales_amount with 0 (Ensures downstream aggregations don't fail).
    
    Args:
        df (pd.DataFrame): Raw sales data.
        
    Returns:
        pd.DataFrame: Cleaned sales data.
    """
    # Drop rows where customer_id is null
    df = df.dropna(subset=["customer_id"])
    
    # Fill missing sales amounts with 0
    df["sales_amount"] = df["sales_amount"].fillna(0)
    
    return df
