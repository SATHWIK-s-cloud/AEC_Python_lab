import pandas as pd

# Extract
data = pd.read_csv("data.csv")

# Transform (Data Cleaning)
data = data.dropna()              # remove missing values
data = data.drop_duplicates()    # remove duplicates

# Example Transformation
data['total'] = data['quantity'] * data['price']

# Load
data.to_csv("cleaned_data.csv", index=False)

print("ETL process completed")