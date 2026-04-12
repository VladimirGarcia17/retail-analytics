import pandas as pd

#Visualization
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

#Import dataset
df = pd.read_csv('D:/Python/retails-analytics/data/raw/online_retail_II.csv')

#Initial Exploration
print("---INITIAL EXPLORATION---")

#First Ten Rows
print("\n---FIRST TEN ROWS---")
print(df.head(10))

#Row and Column Count
print("\n---ROW AND COLUMN COUNT---")
print(df.shape)

#Data Types
print("\n---DATA TYPES---")
print(df.dtypes)

#Descriptive Statistics
print("\n---DESCRIPTIVE STATISTICS---")
print(df.describe())

#Count of null values
print("\n---COUNT OF NULL VALUES---")
print(df.isnull().sum())