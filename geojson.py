import pandas as pd 
import json
import os


# STEP 1: Loading food insecurity Excel data 

df = pd.read_excel('data/MMG2025_2019-2023_Data_To_Share.xlsx', 
                   sheet_name='County', 
                   dtype={'FIPS': str})

print("--Food Insecurity data---")
print(df.shape)
# geo_df = pd.read_csv('data/counties_fips_geometry.csv', dtype={'FIPS': str})

# print(f"This is the shape {geo_df.shape}")

# print(f"The length {geo_df['FIPS'].apply(len).value_counts()}")

# print(f"This is the number of unique FIPS: {geo_df['FIPS'].nunique()}")


# sample = geo_df['geometry'].iloc[0]
# print(type(sample))


# parsed = json.loads(sample)
# print(parsed)