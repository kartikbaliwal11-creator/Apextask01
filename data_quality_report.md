# Task 1 – Data Immersion & Wrangling

## Dataset overview
- Source workbook: `ApexPlanet_DataAnalytics_Dataset.xlsx`
- Worksheet: `Sales_Dataset`
- Original size: 1,000 rows × 12 columns
- Date coverage: 2025-01-01 to 2026-01-01
- Output size: 1,000 rows × 18 columns (includes derived quality flags)

## Data quality assessment
- Missing values: `Age` = 20; `City` = 13; all other source columns = 0.
- Exact duplicate rows: 0.
- Repeated order identifiers: `1` identifier (`ORD100050`) appears in 9 rows. These rows have differing order/customer details, so they were **not deleted**; they are flagged for source-system validation.
- Invalid/unparseable order dates: 0.
- Age outside 0–100: 0 (among non-missing values).
- Product/category combinations: all observed products map consistently to one category in this dataset.
- Sales arithmetic mismatches: 0 rows.

## Cleaning and transformation performed
1. Trimmed leading/trailing whitespace in text columns.
2. Parsed `Order_Date` as a date and exported it in `YYYY-MM-DD` format.
3. Filled 20 missing `Age` values with the source median (41 years). This is a simple imputation and is documented for transparency.
4. Filled 13 missing `City` values with `Unknown`; no city was inferred.
5. Kept all 1,000 rows. No exact duplicate records were found. Repeated `Order_ID` values were flagged rather than removed because the rows contain different transaction details.
6. Added IQR-based outlier flags for `Age`, `Quantity`, `Unit_Price`, and `Total_Sales`. Outlier values were retained, not automatically deleted.
7. Added `Sales_Calculation_Check` to validate `Total_Sales = Quantity × Unit_Price` (tolerance 0.01).

## Outlier profiling (1.5 × IQR rule)
- **Age:** lower bound -4.50, upper bound 87.50; flagged rows: 0.
- **Quantity:** lower bound -4.50, upper bound 15.50; flagged rows: 0.
- **Unit_Price:** lower bound -21529.27, upper bound 72937.37; flagged rows: 0.
- **Total_Sales:** lower bound -187917.74, upper bound 438707.26; flagged rows: 19.

## Important notes
- The source does not specify a currency, so the report does not assign one.
- The repeated `Order_ID` should be checked with the data provider. The cleaning process preserves the original rows and identifier values.
- Median imputation changes the missing `Age` values; use the `Age` field with awareness of this treatment, or use the original workbook when an un-imputed source value is required.

## Deliverables
- `data_dictionary.csv`
- `cleaned_sales_dataset.csv`
- `cleaned_sales_dataset.xlsx` (cleaned data and dictionary worksheets)
- `cleaning_script.py`
- `data_quality_report.md`
