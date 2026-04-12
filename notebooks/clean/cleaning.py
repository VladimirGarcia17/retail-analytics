import pandas as pd

#Visualization
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

#Import dataset
df = pd.read_csv('D:/Python/retails-analytics/data/raw/online_retail_II.csv')

#Remove rows where Customer ID is null
df = df.dropna(subset=['Customer ID'])
df['Customer ID'] = df['Customer ID'].astype(int).astype(str)

print("Rows after removing nulls:", df.shape[0])

#Remove rows where Quantity is less than or equal to 0
df = df[df['Quantity'] > 0]

print("Rows where quantity is greater than 0:", df.shape[0])

#Remove rows where UnitPrice is less than or equal 0
df = df[df['Price'] > 0]

print("Rows where Price is greater than 0:", df.shape[0])

#Convert InvoiceDate to datetime
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')

#Remove cancelled invoices
df = df[~df['Invoice'].str.startswith('C')]
print("Rows after removing cancellations:", df.shape[0])

#Create TotalPrice column
df['TotalPrice'] = df['Quantity'] * df['Price']

#Remove Duplicates
df = df.drop_duplicates()

#Check Remaining Nulls
print("\n---REMAINING NULLS---")
print(df.isnull().sum())

#Ensure date format before exporting
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate']).dt.strftime('%Y-%m-%d')

#Export Clean Dataset
df.to_csv('D:/Python/retails-analytics/data/clean/retail_clean.csv', index=False)