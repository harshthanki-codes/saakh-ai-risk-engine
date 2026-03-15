import pandas as pd

# Load raw dataset
df = pd.read_csv("data/transactions_raw.csv")

# Keep only required columns
df = df[["Amount", "Class"]]

# Rename columns for business clarity
df.rename(
    columns={
        "Amount": "transaction_amount",
        "Class": "is_fraud"
    },
    inplace=True
)

# Feature engineering (simulate SME behavior)
df["delay_days"] = (df["transaction_amount"] / 1000).astype(int)
df["transaction_frequency"] = (df["transaction_amount"] / 500).astype(int)

# Save cleaned data
df.to_csv("data/transactions_clean.csv", index=False)

print("✅ Data preparation completed successfully")
