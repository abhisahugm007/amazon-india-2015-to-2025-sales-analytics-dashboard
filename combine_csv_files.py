import pandas as pd
import os

# Define the dataset folder path
dataset_folder = (
    r"D:\GUVI\amazon-india-2015-to-2025-sales-analytics-dashboard\amazon_data"
)

# List of CSV files to combine (2015-2025)
csv_files = [
    "amazon_india_2015.csv",
    "amazon_india_2016.csv",
    "amazon_india_2017.csv",
    "amazon_india_2018.csv",
    "amazon_india_2019.csv",
    "amazon_india_2020.csv",
    "amazon_india_2021.csv",
    "amazon_india_2022.csv",
    "amazon_india_2023.csv",
    "amazon_india_2024.csv",
    "amazon_india_2025.csv",
]

# Initialize an empty list to store dataframes
all_dataframes = []

# Read each CSV file and append to the list
for file in csv_files:
    file_path = os.path.join(dataset_folder, file)
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        all_dataframes.append(df)
        print(f"Loaded: {file} - Shape: {df.shape}")
    else:
        print(f"File not found: {file}")

# Combine all dataframes into one
combined_df = pd.concat(all_dataframes, ignore_index=True)

# Display combined dataframe info
print(f"\nCombined DataFrame Shape: {combined_df.shape}")
print(f"Total Records: {len(combined_df)}")
print(f"\nFirst few rows:")
print(combined_df.head())

# Save the combined dataframe to a new CSV file
output_file = os.path.join(dataset_folder, "amazon_india_complete_2015_2025.csv")
combined_df.to_csv(output_file, index=False, encoding="utf-8-sig")

print(f"\nCombined file saved successfully at: {output_file}")
