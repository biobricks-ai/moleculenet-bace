import pyarrow.parquet as pq
import sys

try:
    table = pq.read_table("brick/bace.parquet")
    print(f"Read {table.num_rows} rows.")
    sys.exit(0)
except Exception as e:
    print(f"Error reading parquet: {e}")
    sys.exit(1)
