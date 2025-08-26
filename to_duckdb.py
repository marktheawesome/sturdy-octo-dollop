import duckdb
import pandas as pd

csv_file = "project_data.xlsx"

# Path to your parquet file
parquet_file = "project_data.parquet"

# Path to your DuckDB database file
duckdb_file = "project_data.duckdb"

csv_df = pd.read_excel(csv_file)
csv_df.to_parquet(parquet_file)

# Connect to (or create) a DuckDB file
con = duckdb.connect(duckdb_file)

# Read parquet into DuckDB and create a persistent table
con.execute(f"""
    CREATE TABLE my_table AS
    SELECT * FROM parquet_scan('{parquet_file}')
""")

con.close()