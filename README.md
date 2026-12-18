# ApexPlanet Data Analytics Internship – Task 1

This repository contains the Task 1 deliverables for **Data Immersion & Wrangling**.

## Files
- `data_dictionary.csv` – source fields, types, meanings and business relevance, plus derived quality flags.
- `cleaned_sales_dataset.csv` – analysis-ready data.
- `cleaned_sales_dataset.xlsx` – cleaned data and data dictionary in separate worksheets.
- `cleaning_script.py` – reproducible Python/Pandas cleaning workflow.
- `data_quality_report.md` – profiling results, cleaning decisions and validation notes.

## Run the script
Install dependencies:
```bash
pip install pandas numpy openpyxl
```
Run from the directory containing the source workbook:
```bash
python cleaning_script.py ApexPlanet_DataAnalytics_Dataset.xlsx
```

## Data handling decisions
Missing ages are imputed with the median; missing cities are labeled `Unknown`. No rows are deleted. The repeated `Order_ID` is flagged for source review because the corresponding rows have different transaction details. IQR outliers are flagged but retained. Sales totals are checked against `Quantity × Unit_Price`.

## Source
The original workbook supplied for ApexPlanet Task 1 (`Sales_Dataset` worksheet).
