# LinkedIn Walkthrough Script (3–5 minutes)

Hello everyone. I’m presenting my Task 1 project for the ApexPlanet Data Analytics Internship: Data Immersion and Wrangling.

I worked with the supplied Excel workbook, using its Sales_Dataset worksheet. The original dataset contains 1,000 records and 12 columns, covering order details, customers, demographics, products, quantities, unit prices and total sales.

First, I familiarized myself with the columns and created a data dictionary. It documents each field’s data type, meaning and potential business relevance.

Next, I assessed data quality. I found 20 missing Age values and 13 missing City values. There were no fully duplicated rows. However, the Order_ID value ORD100050 appears in nine rows with different customer and transaction details. I preserved those records and added a flag rather than deleting potentially valid transactions. I also checked date parsing, age ranges, product-to-category consistency and the sales calculation.

For cleaning, I standardized text whitespace, converted Order_Date to a date format, filled missing ages with the dataset median of 41, and labeled missing cities as Unknown. I retained all records. I added IQR-based outlier flags for the numeric measures, rather than removing outliers automatically. Finally, I added a check to compare Total_Sales with Quantity multiplied by Unit_Price.

The resulting dataset contains 1,000 rows and includes additional quality-control columns. The sales arithmetic check passed for every row. The repeated order identifier remains clearly flagged for validation with the data source.

The project repository includes the data dictionary, cleaned CSV and Excel files, Python cleaning script, and data quality report.

Thank you for watching.
