import pandas as pd
import json

# This script reads your dataset and creates a JSON file containing
# unique, sorted lists of countries and crops for the UI dropdowns.

# Load the dataset
try:
    df = pd.read_csv('yield_df.csv')
except FileNotFoundError:
    print("Error: 'yield_df.csv' not found. Please place it in the same directory.")
    exit()

# Get unique, sorted lists for 'Area' (countries) and 'Item' (crops)
unique_areas = sorted(df['Area'].unique().tolist())
unique_items = sorted(df['Item'].unique().tolist())

# Create a dictionary to hold the data
dropdown_data = {
    'areas': unique_areas,
    'items': unique_items
}

# Save the data to a JSON file
file_path = 'dropdown_data.json'
with open(file_path, 'w') as f:
    json.dump(dropdown_data, f, indent=4)

print(f"Successfully created '{file_path}' with {len(unique_areas)} countries and {len(unique_items)} crops.")
print("This file will be used to populate the dropdowns in the web UI.")
