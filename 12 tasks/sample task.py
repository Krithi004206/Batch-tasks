# "Prepare a dataset extracted from an SQL database for further analysis. The dataset contains various fields, but before it can be utilized effectively, several preprocessing steps need to be performed. The requirements include,

# Remove Duplicates and replace null values with 'NA'
# Remove special characters
# Formatting date column 
# Concatenate columns."
import pandas as pd

# Load the sample database
file_path = "sample_employee_db.csv"  # or full path if needed
df = pd.read_csv(file_path)

print("Raw Data:")
print(df.head())

print(df)


# ============================================
# 4. Remove Duplicate Records
# ============================================

df = df.drop_duplicates()
print("\nAfter Removing Duplicates:")
print(df)


# ============================================
# 5. Replace NULL Values with 'NA'
# ============================================

df = df.fillna("NA")
print("\nAfter Replacing NULLs:")
print(df)


# ============================================
# 6. Remove Special Characters
# (Except alphabets, numbers, and space)
# ============================================

text_columns = ['first_name', 'last_name', 'city', 'department']

for col in text_columns:
    if col in df.columns:
        df[col] = df[col].astype(str).str.replace(
            r'[^a-zA-Z0-9 ]', '', regex=True
        )

print("\nAfter Removing Special Characters:")
print(df)


# ============================================
# 7. Format Date Column
# (Standardize to YYYY-MM-DD)
# ============================================

if 'join_date' in df.columns:
    df['join_date'] = pd.to_datetime(
        df['join_date'], errors='coerce'
    ).dt.strftime('%Y-%m-%d')

print("\nAfter Formatting Date Column:")
print(df)


# ============================================
# 8. Concatenate Columns
# (Create Full Name)
# ============================================

if {'first_name', 'last_name'}.issubset(df.columns):
    df['full_name'] = df['first_name'] + ' ' + df['last_name']

print("\nAfter Concatenating Columns:")
print(df)


# ============================================
# 9. Select Final Columns for Analysis
# ============================================

final_columns = [
    'emp_id',
    'full_name',
    'email',
    'department',
    'join_date',
    'city'
]

df_final = df[final_columns]

print("\nFinal Cleaned Dataset:")
print(df_final)


# ============================================
# 10. Save Cleaned Data for Analytics
# ============================================

df_final.to_csv("employees_cleaned.csv", index=False)

print("\nCleaned data saved as employees_cleaned.csv")
