import pandas as pd
import numpy as np

# 1. Load the raw dataset
# Replace 'your_dataset.csv' with the actual file name
df = pd.read_csv(r'C:\Users\User\Downloads\marketing_campaign.csv')
print("Original Data Shape:", df.shape)

# 2. Rename column headers to be clean and uniform (lowercase, no spaces) 
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# 3. Remove duplicate rows 
df = df.drop_duplicates()

# 4. Identify and handle missing values 
# Check for nulls: print(df.isnull().sum())
# Strategy A: Drop rows where critical columns have missing data
# Example column
# Strategy B: Fill missing numeric values with the median/mean
# df['age'] = df['age'].fillna(df['age'].median())
# Strategy C: Fill missing categorical values with a placeholder
# df['gender'] = df['gender'].fillna('Unknown')

# 5. Standardize text values 
# Example: Standardizing a 'gender' column to be fully capitalized
if 'gender' in df.columns:
    df['gender'] = df['gender'].str.upper().str.strip()
    df['gender'] = df['gender'].replace({'M': 'MALE', 'F': 'FEMALE'})

# 6. Convert date formats to a consistent type (e.g., dd-mm-yyyy) [cite: 9]
if 'date' in df.columns:
    # First, convert to a standard pandas datetime object 
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    # Then format it to dd-mm-yyyy [cite: 9]
    df['date'] = df['date'].dt.strftime('%d-%m-%Y')

# 7. Check and fix data types 
# Example: Ensuring age is an integer 
if 'age' in df.columns:
    df['age'] = df['age'].fillna(0).astype(int) 

# 8. Save the cleaned dataset 
df.to_csv('cleaned_dataset.csv', index=False)
print("Cleaned Data Shape:", df.shape)
print("Data cleaning complete. File saved as 'cleaned_dataset.csv'.")