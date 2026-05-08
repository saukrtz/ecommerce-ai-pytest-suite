import pytest
import pandas as pd
from pipeline.sales_transform import clean_sales_data 

# Fixtures
@pytest.fixture
def sales_data():
    """Fixture with separate rows for dropping vs filling."""
    data = {
        "customer_id": [1, 2, None, 4],
        "sales_amount": [10.99, None, 15.00, 7.99] # Row 1 has null sales, Row 2 has null ID
    }
    return pd.DataFrame(data)

@pytest.fixture
def empty_sales_data():
    return pd.DataFrame(columns=["customer_id", "sales_amount"])

@pytest.fixture
def all_null_sales_data():
    data = {
        "customer_id": [None, None, None, None],
        "sales_amount": [None, None, None, None]
    }
    return pd.DataFrame(data)

@pytest.fixture
def negative_sales_data():
    data = {
        "customer_id": [1, 2, 3, 4],
        "sales_amount": [-10.99, -5.99, -7.99, -2.99]
    }
    return pd.DataFrame(data)

# Positive tests
def test_clean_sales_data_logic(sales_data):
    """Test standard cleaning logic (drops null IDs, fills null sales)."""
    cleaned_data = clean_sales_data(sales_data)
    
    # Assert Row with None ID (original index 2) was dropped
    assert len(cleaned_data) == 3
    
    # Assert Row with None Sales (original index 1) was filled with 0.0
    assert cleaned_data.loc[1, "sales_amount"] == 0.0
    
    # Assert valid row (original index 3) remained unchanged
    assert cleaned_data.loc[3, "sales_amount"] == 7.99

# Null handling (Explicitly verified via logic test above)
def test_clean_sales_data_preserves_schema(sales_data):
    cleaned_data = clean_sales_data(sales_data)
    assert "customer_id" in cleaned_data.columns
    assert "sales_amount" in cleaned_data.columns

# Edge cases
def test_clean_sales_data_empty_dataframe(empty_sales_data):
    cleaned_data = clean_sales_data(empty_sales_data)
    assert cleaned_data.shape == (0, 2)

def test_clean_sales_data_all_nulls(all_null_sales_data):
    cleaned_data = clean_sales_data(all_null_sales_data)
    assert cleaned_data.shape == (0, 2)

def test_clean_sales_data_negative_sales_amount(negative_sales_data):
    cleaned_data = clean_sales_data(negative_sales_data)
    assert len(cleaned_data) == 4
    assert cleaned_data["sales_amount"].min() < 0