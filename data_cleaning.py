# import pandas as pd

# df = pd.read_excel(r"C:\Users\Parth Patel\OneDrive\Desktop\DAA1\Semester - 2\Data Analytics Capstone\capstone-portfolio\scripts\data_cleaning.py")

# print(df.head())

# # Missing values per column
# print("\nMissing values per column:\n")
# print(df.isnull().sum())

# # Total missing values
# print("\nTotal missing values:", df.isnull().sum().sum())

# missing_summary = pd.DataFrame({
#     "Missing Values": df.isnull().sum(),
#     "Percentage (%)": (df.isnull().mean() * 100).round(2)
# })

# print("\nMissing Summary:\n")
# print(missing_summary)

# # Empty strings
# print("\nEmpty values:\n", (df == "").sum())

# # 'Unknown' values
# print("\nUnknown values:\n", (df == "Unknown").sum())

# # 'NA' values
# print("\nNA values:\n", (df == "NA").sum())

# print("\nDuplicate rows:", df.duplicated().sum())

# print("\nShape:", df.shape)
# print("\nData Types:\n", df.dtypes)
# print("\nSummary Stats:\n", df.describe())
# import pandas as pd

# df = pd.read_csv(r"C:\Users\Parth Patel\OneDrive\Desktop\DAA1\Semester - 2\Data Analytics Capstone\Project\Canada Vapes Dataset 2.csv")

# # Basic info
# print("\nShape:", df.shape)

# # Missing values
# print("\nMissing values per column:\n")
# print(df.isnull().sum())

# print("\nTotal Missing:", df.isnull().sum().sum())

# print("\n'Unknown' values:\n", (df == "Unknown").sum())
# print("\nEmpty values:\n", (df == "").sum())
# print("\nNA values:\n", (df == "NA").sum())

# print("\nDuplicate rows:", df.duplicated().sum())

# # Remove duplicates
# df = df.drop_duplicates()

# # Fill missing Product(s)
# df['Product(s)'] = df['Product(s)'].fillna("Unknown Product")

# # Fill missing Coupon(s)
# df['Coupon(s)'] = df['Coupon(s)'].fillna("No Coupon")

# # Fix Attribution
# df['Attribution'] = df['Attribution'].replace("Unknown", "Unknown Source")




import pandas as pd
import numpy as np

# =========================
# 1. LOAD DATA
# =========================
file_path = r"C:\Users\Parth Patel\OneDrive\Desktop\DAA1\Semester - 2\Data Analytics Capstone\capstone-portfolio\data\sample_data.csv"

df = pd.read_csv(file_path)

print("=" * 60)
print("ORIGINAL DATASET OVERVIEW")
print("=" * 60)
print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

# =========================
# 2. BASIC INFO
# =========================
print("\n" + "=" * 60)
print("DATA TYPES")
print("=" * 60)
print(df.dtypes)

print("\n" + "=" * 60)
print("FIRST 5 ROWS")
print("=" * 60)
print(df.head())

# =========================
# 3. MISSING VALUE CHECK
# =========================
print("\n" + "=" * 60)
print("MISSING VALUES PER COLUMN")
print("=" * 60)
missing_values = df.isnull().sum()
print(missing_values)

total_missing = df.isnull().sum().sum()
print("\nTotal Missing Values:", total_missing)

missing_percentage = (df.isnull().mean() * 100).round(2)
print("\n" + "=" * 60)
print("MISSING VALUE PERCENTAGE")
print("=" * 60)
print(missing_percentage)

missing_summary = pd.DataFrame({
    "Missing Values": missing_values,
    "Percentage (%)": missing_percentage
})
print("\n" + "=" * 60)
print("MISSING VALUE SUMMARY")
print("=" * 60)
print(missing_summary)

# =========================
# 4. HIDDEN MISSING VALUE CHECK
# =========================
print("\n" + "=" * 60)
print("HIDDEN MISSING VALUE CHECK")
print("=" * 60)

unknown_values = (df == "Unknown").sum(numeric_only=False)
empty_values = (df == "").sum(numeric_only=False)
na_string_values = (df == "NA").sum(numeric_only=False)

print("\n'Unknown' values:\n")
print(unknown_values)

print("\nEmpty string values:\n")
print(empty_values)

print("\n'NA' string values:\n")
print(na_string_values)

# =========================
# 5. DUPLICATE CHECK
# =========================
print("\n" + "=" * 60)
print("DUPLICATE CHECK")
print("=" * 60)
duplicate_count = df.duplicated().sum()
print("Duplicate rows:", duplicate_count)

# =========================
# 6. CLEAN COLUMN NAMES
# =========================
df.columns = (
    df.columns.str.strip()
              .str.lower()
              .str.replace(" ", "_")
              .str.replace(r"[()]", "", regex=True)
)

print("\n" + "=" * 60)
print("CLEANED COLUMN NAMES")
print("=" * 60)
print(df.columns.tolist())

# =========================
# 7. REMOVE DUPLICATES
# =========================
df = df.drop_duplicates()

print("\n" + "=" * 60)
print("SHAPE AFTER REMOVING DUPLICATES")
print("=" * 60)
print(df.shape)

# =========================
# 8. HANDLE MISSING VALUES
# =========================
# Fill missing product values
df['products'] = df['products'].fillna("Unknown Product")

# Fill missing coupon values
df['coupons'] = df['coupons'].fillna("No Coupon")

# Replace hidden missing values in attribution
df['attribution'] = df['attribution'].replace("Unknown", "Unknown Source")

# =========================
# 9. CONVERT DATA TYPES
# =========================
df['date'] = pd.to_datetime(df['date'], errors='coerce')

if "items_sold" in df.columns:
    df["items_sold"] = pd.to_numeric(df["items_sold"], errors="coerce")

if "net_sales" in df.columns:
    df["net_sales"] = pd.to_numeric(df["net_sales"], errors="coerce")

# =========================
# 10. CREATE USEFUL FEATURES
# =========================
if "date" in df.columns:
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["month_name"] = df["date"].dt.month_name()
    df["day"] = df["date"].dt.day
    df["day_name"] = df["date"].dt.day_name()
    df["hour"] = df["date"].dt.hour
    df["year_month"] = df["date"].dt.to_period("M").astype(str)

if "coupons" in df.columns:
    df["coupon_used"] = np.where(df["coupons"] == "No Coupon", "No", "Yes")

if "products" in df.columns:
    df["products_missing_flag"] = np.where(df["products"] == "Unknown Product", 1, 0)

if "coupons" in df.columns:
    df["coupons_missing_flag"] = np.where(df["coupons"] == "No Coupon", 1, 0)

if "items_sold" in df.columns and "net_sales" in df.columns:
    df["avg_sale_per_item"] = np.where(
        df["items_sold"] > 0,
        df["net_sales"] / df["items_sold"],
        np.nan
    )

# =========================
# 11. CHECK NEGATIVE VALUES
# =========================
print("\n" + "=" * 60)
print("NEGATIVE VALUE CHECK")
print("=" * 60)

if "net_sales" in df.columns:
    negative_sales = (df["net_sales"] < 0).sum()
    print("Negative net_sales values:", negative_sales)

if "items_sold" in df.columns:
    negative_items = (df["items_sold"] < 0).sum()
    print("Negative items_sold values:", negative_items)

# =========================
# 12. FINAL QUALITY CHECK
# =========================
print("\n" + "=" * 60)
print("FINAL QUALITY CHECK AFTER CLEANING")
print("=" * 60)
print("Final Shape:", df.shape)

print("\nMissing values after cleaning:\n")
print(df.isnull().sum())

print("\nTotal missing values after cleaning:", df.isnull().sum().sum())

print("\nPreview of cleaned data:\n")
print(df.head())

# =========================
# 13. SAVE CLEANED FILE
# =========================
output_path = "../data/canada_vapes_cleaned_data.csv"
df.to_csv(output_path, index=False)

print("\n" + "=" * 60)
print("CLEANED FILE SAVED SUCCESSFULLY")
print("=" * 60)
print("Saved to:", output_path)

# =========================
# 14. OPTIONAL SUMMARY FOR REPORT
# =========================
print("\n" + "=" * 60)
print("REPORT-READY SUMMARY")
print("=" * 60)
print(f"Original rows included in analysis: {93490}")
print(f"Final rows after removing duplicates: {df.shape[0]}")
print("Key findings:")
print("- Product(s) missing values were replaced with 'Unknown Product'")
print("- Coupon(s) missing values were replaced with 'No Coupon'")
print("- Attribution 'Unknown' values were relabeled as 'Unknown Source'")
print("- Duplicate rows were removed")
print("- Date and numeric fields were converted into proper format")
print("- New analysis fields such as year, month, hour, and coupon_used were created")