import pandas as pd

# Sample Customer Dataset
data = {
    "Customer_ID": [1, 2, 3, 4, 5, 6],
    "Age": [22, 25, 45, 52, 23, 48],
    "Annual_Income": [25000, 30000, 80000, 90000, 28000, 85000]
}

df = pd.DataFrame(data)

print("Customer Dataset Loaded")
print(df)

# Save Dataset
df.to_csv("customers.csv", index=False)