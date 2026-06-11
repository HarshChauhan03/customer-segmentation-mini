import pandas as pd
from sklearn.cluster import KMeans

# Load Dataset
df = pd.read_csv("customers.csv")

# Features
X = df[["Age", "Annual_Income"]]

# K-Means Model
model = KMeans(n_clusters=2, random_state=42)

df["Cluster"] = model.fit_predict(X)

print("Customer Segments:")
print(df)