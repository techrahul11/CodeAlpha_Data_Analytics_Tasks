import pandas as pd
import numpy as np

# 1. Generate a mock dataset for analysis
np.random.seed(42)
data = {
    'OrderID': range(101, 201),
    'Product_Category': np.random.choice(['Electronics', 'Clothing', 'Home', 'Books'], size=100),
    'Sales_Amount': np.random.uniform(10.0, 500.0, size=100).round(2),
    'Quantity': np.random.randint(1, 5, size=100),
    'Feedback_Rating': np.random.choice([1, 2, 3, 4, 5, np.nan], size=100, p=[0.1, 0.1, 0.2, 0.3, 0.2, 0.1])
}
df = pd.DataFrame(data)

# 2. Explore Data Structure
print("--- 1. DATASET PREVIEW ---")
print(df.head(), "\n")

print("--- 2. DATA TYPES & STRUCTURE ---")
print(df.info(), "\n")

# 3. Detect Missing Data Issues
print("--- 3. MISSING VALUE COUNT ---")
print(df.isnull().sum(), "\n")

# 4. Statistical Summary (Validating trends & anomalies)
print("--- 4. STATISTICAL SUMMARY ---")
print(df.describe(), "\n")

# 5. Answering Meaningful Questions: Which category generates the most revenue?
print("--- 5. TOTAL SALES BY CATEGORY ---")
category_sales = df.groupby('Product_Category')['Sales_Amount'].sum().sort_values(ascending=False)
print(category_sales)