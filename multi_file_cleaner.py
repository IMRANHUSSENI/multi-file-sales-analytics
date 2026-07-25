import pandas as pd
from pathlib import Path

input_folder = Path("input_files")
excel_files = list(input_folder.glob("*.xlsx"))

if not excel_files:
    print("No Excel files found in input_files folder.")
    exit()
    
output_folder = Path("output")

output_folder.mkdir(exist_ok=True)

#print("Excel files found:", len(excel_files))
#print(excel_files)


dataframe = []

successful_files = 0
failed_files = 0

for file in excel_files:
    try:
        df = pd.read_excel(file)
        dataframe.append(df)

        successful_files += 1

        print(f"Loaded successfully: {file.name}")

    except Exception as e:
        failed_files += 1

        print(f"Error reading {file.name}: {e}")
# AFTER the loop
print("Successful files:", successful_files)
print("Failed files:", failed_files)        
    
#print("Files loaded:", len(dataframe))    


combined_df = pd.concat(
    dataframe,
    ignore_index=True
)

required_columns = [
    "Customer_Name",
    "Product",
    "Quantity",
    "Price",
    "Sale_Date",
    "Salesperson"
]

missing_columns = [
    column for column in required_columns
    if column not in combined_df.columns
]

if missing_columns:
    print("Missing required columns:", missing_columns)
    exit()
else:
    print("All required columns are present.")

rows_before = combined_df.shape[0]
#print("Rows before cleaning:", rows_before)
missing_before = combined_df.isnull().sum().sum()
#print("Missing values before cleaning:", missing_before)


#print("Combined Shape:", combined_df.shape)
    
combined_df["Customer_Name"] = (
    combined_df["Customer_Name"]
    .fillna("Missing Name")
    .str.strip()
    .str.title()
)

#print(combined_df["Customer_Name"])


combined_df["Product"] = (
    combined_df["Product"]
    .fillna("Unknown")
    .str.strip()
    .str.title()
)
    
#print(combined_df["Product"])

combined_df["Salesperson"] = (
    combined_df["Salesperson"]
    .fillna("Unknown")
    .str.strip()
    .str.title()
)

#print(combined_df["Salesperson"])

combined_df["Quantity"] = pd.to_numeric(
    combined_df["Quantity"],
    errors="coerce"
)

combined_df["Quantity"] = (
    combined_df["Quantity"]
    .fillna(0)
    .astype(int)
)


#print(combined_df["Quantity"])

combined_df["Price"] = (
    combined_df["Price"]
    .astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)

combined_df["Price"] = pd.to_numeric(
    combined_df["Price"],
    errors="coerce"
)

#print(combined_df["Price"])

combined_df["Sale_Date"] = pd.to_datetime(
    combined_df["Sale_Date"],
    dayfirst=True,
    errors="coerce"
)

#print(combined_df["Sale_Date"])

#print("Final Shape:", combined_df.shape)

#print("\nMissing Values:")
#print(combined_df.isnull().sum())

combined_df.to_excel(
    output_folder / "cleaned_all_sales.xlsx",
    index=False
)




#print("Cleaned Excel file created successfully!")


missing_after = combined_df.isnull().sum().sum()
report = f"""
DATA CLEANING REPORT
====================

Files Successfully Processed: {successful_files}
Files Failed: {failed_files}

Rows Before Cleaning: {rows_before}
Missing Values Before Cleaning: {missing_before}
Missing Values After Cleaning: {missing_after}

Final Rows: {combined_df.shape[0]}
Final Columns: {combined_df.shape[1]}
"""

with open(output_folder / "cleaning_report.txt", "w") as file:
    file.write(report)

#print("Cleaning report created successfully!")
#print("Missing values after cleaning:", missing_after)


#print(combined_df.isnull().sum())


