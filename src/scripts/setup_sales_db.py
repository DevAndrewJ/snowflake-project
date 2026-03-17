import os
import sys

# Ensure the scripts directory is in the path to import test_postgres_connection
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from test_postgres_connection import create_connection

def run_sql_file(connection, filepath):
    """Reads a SQL file and executes its contents."""
    print(f"Executing: {filepath}")
    with open(filepath, 'r') as file:
        sql = file.read()
    
    try:
        connection.run(sql)
        print(f"✅ Successfully executed {os.path.basename(filepath)}")
    except Exception as e:
        print(f"❌ Failed to execute {os.path.basename(filepath)}. Error: {e}")

if __name__ == "__main__":
    print("Connecting to PostgreSQL to provision Sales database...")
    conn = create_connection()
    
    if conn:
        base_dir = os.path.dirname(__file__)
        sql_dir = os.path.join(base_dir, '..', 'sql')
        
        # Define paths to our new SQL scripts
        create_table_sql = os.path.join(sql_dir, 'create_sales_table.sql')
        insert_data_sql = os.path.join(sql_dir, 'insert_sales_data.sql')
        
        # Execute scripts
        run_sql_file(conn, create_table_sql)
        run_sql_file(conn, insert_data_sql)
        
        # Verify insertion
        result = conn.run("SELECT COUNT(*) FROM Sales;")
        print(f"Total rows in Sales table: {result[0][0]}")
        
        conn.close()
        print("Done. Connection closed.")
    else:
        print("Could not establish connection. Please check your .env credentials.")
