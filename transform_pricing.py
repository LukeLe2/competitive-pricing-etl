import pandas as pd  # Core library for tabular data manipulation

# 1. Load sample input (swap for pd.read_excel(...) if reading a raw .xlsx export)
input_path = "sample_pricing_export.csv"
output_path = "pricing_ready_for_sql.csv"
df = pd.read_csv(input_path)

# 2. Rename raw export columns to a standardized internal schema
df = df.rename(columns={
    "SKU_ID": "sku_id",
    "Raw_Category": "raw_category",
    "Store_Price": "own_price",
    "Competitor_Price": "competitor_price",
    "Sales_Volume": "sales_volume",
})

# 3. Coerce numeric fields (prevents errors from blanks or stray text)
for col in ["own_price", "competitor_price", "sales_volume"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 4. Drop zero-volume or missing-volume SKUs (not relevant for promo targeting)
df = df[df["sales_volume"].notna() & (df["sales_volume"] > 0)].copy()

# 5. Keep only items priced at or below the competitor benchmark
df = df[df["own_price"] <= df["competitor_price"]].copy()

# 6. Calculate price variance in % (negative = cheaper than competitor)
df["price_diff_pct"] = ((df["own_price"] - df["competitor_price"]) / df["competitor_price"]) * 100
df["price_diff_pct"] = df["price_diff_pct"].round(2)

# 7. Map granular raw categories into reporting buckets
category_mapping = {
    "Carbonated Beverages": "Beverages",
    "Still Water": "Beverages",
    "Energy Drinks": "Beverages",
    "Plain Yogurt": "Dairy",
    "Fresh Cheese": "Dairy",
    "Potato Chips": "Snacks & Grocery",
    "Cookies & Crackers": "Snacks & Grocery",
    "Dry Pasta": "Snacks & Grocery",
}
df["category_group"] = df["raw_category"].map(category_mapping).fillna("Other")

# 8. Place price_diff_pct right next to own_price for quick comparison
ordered_columns = [
    "sku_id",
    "category_group",
    "raw_category",
    "own_price",
    "price_diff_pct",
    "competitor_price",
    "sales_volume",
]
df = df[ordered_columns]

# 9. Sort descending by sales volume to surface hero SKUs
df = df.sort_values(by="sales_volume", ascending=False).reset_index(drop=True)

# 10. Export cleaned dataset for SQL joins / merchandising review
df.to_csv(output_path, index=False)

# Print summary table to console for quick verification
print(df.to_string(index=False))
