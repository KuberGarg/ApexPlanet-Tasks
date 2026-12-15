APEXPLANET INTERNSHIP - TASK 1
DATA IMMERSION & WRANGLING

Files in this folder:
1. ApexPlanet_Original_Dataset.xlsx
   The original dataset supplied for the task.

2. ApexPlanet_Data_Dictionary.xlsx
   Automatically generated column details, including data type, non-null count,
   missing count, unique count and sample values.

3. ApexPlanet_Data_Quality_Assessment.txt
   Summary of the data quality checks and cleaning actions.

4. ApexPlanet_Cleaned_Dataset.xlsx
   Dataset after the cleaning steps listed in the quality report.

5. ApexPlanet_Task1_Code.py
   Reproducible Google Colab Python script for the task.

How to run the script:
- Open Google Colab.
- Upload ApexPlanet_Task1_Code.py or copy its contents into a notebook cell.
- Run the code and upload the original Excel dataset when prompted.

Notes:
- Only exact duplicate rows are removed.
- Repeated Order_ID values are retained for investigation.
- Outliers are identified for review, not automatically deleted.
- Missing Age values are filled with the median.
- Missing City values are filled with the mode.
- Order_Date is converted to datetime.

Dataset worksheet used: Sales_Dataset
Original shape: 1000 rows x 12 columns
Cleaned shape: 1000 rows x 12 columns
