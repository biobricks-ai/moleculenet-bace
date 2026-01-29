import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

input_path = "download/bace.csv"
output_path = "brick/bace.parquet"

# Read the CSV file
df = pd.read_csv(input_path)

# Normalize column names: lowercase, replace spaces/dots with underscores
df.columns = df.columns.str.lower().str.replace('.', '_', regex=False).str.replace(' ', '_', regex=False)

# Ensure SMILES column is named 'smiles' if it exists as something else commonly used
# Checking expected columns.
# Usually deepchem datasets have 'mol', 'smiles' or similar.
# I'll rename 'mol' to 'smiles' if 'smiles' doesn't exist but 'mol' does.
if 'mol' in df.columns and 'smiles' not in df.columns:
    df.rename(columns={'mol': 'smiles'}, inplace=True)

# Write to parquet
table = pa.Table.from_pandas(df)
pq.write_table(table, output_path)

print(f"Converted {input_path} to {output_path}")
print(f"Columns: {df.columns.tolist()}")
print(f"Shape: {df.shape}")
