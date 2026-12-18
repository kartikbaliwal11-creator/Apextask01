"""
ApexPlanet Internship – Task 1: Data Immersion & Wrangling
Usage:
    python cleaning_script.py ApexPlanet_DataAnalytics_Dataset.xlsx
Requires: pandas, numpy, openpyxl
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

default_source = Path("ApexPlanet_DataAnalytics_Dataset.xlsx")
fallback_source = Path("cleaned_sales_dataset.xlsx")

if len(sys.argv) > 1:
    source = Path(sys.argv[1])
elif default_source.exists():
    source = default_source
elif fallback_source.exists():
    source = fallback_source
else:
    raise FileNotFoundError(
        "Source Excel file not found. Place ApexPlanet_DataAnalytics_Dataset.xlsx "
        "in this folder or run: python cleaning_script.py <path-to-source.xlsx>"
    )

if not source.exists():
    raise FileNotFoundError(f"Source Excel file not found: {source}")

available_sheets = pd.ExcelFile(source).sheet_names
sheet_name = "Sales_Dataset" if "Sales_Dataset" in available_sheets else (
    "Cleaned_Data" if "Cleaned_Data" in available_sheets else available_sheets[0]
)

output_dir = Path("task1_output")
output_dir.mkdir(exist_ok=True)

df = pd.read_excel(source, sheet_name=sheet_name)
for col in df.select_dtypes(include=["object", "string"]).columns:
    df[col] = df[col].astype("string").str.strip()

df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
df["Age"] = df["Age"].fillna(df["Age"].median())
df["City"] = df["City"].fillna("Unknown")
df["Order_ID_Duplicate_Flag"] = df["Order_ID"].duplicated(keep=False)

for col in ["Age", "Quantity", "Unit_Price", "Total_Sales"]:
    q1, q3 = df[col].quantile([0.25, 0.75])
    iqr = q3 - q1
    df[f"{col}_Outlier_Flag"] = (df[col] < q1 - 1.5 * iqr) | (df[col] > q3 + 1.5 * iqr)

df["Sales_Calculation_Check"] = np.isclose(
    df["Total_Sales"], df["Quantity"] * df["Unit_Price"], atol=0.01
)
df.to_csv(output_dir / "cleaned_sales_dataset.csv", index=False, date_format="%Y-%m-%d")
with pd.ExcelWriter(output_dir / "cleaned_sales_dataset.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, index=False, sheet_name="Cleaned_Data")
print(f"Cleaned {len(df)} rows. Outputs saved in: {output_dir.resolve()}")
