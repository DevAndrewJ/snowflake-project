import os
import pg8000.native
from dotenv import load_dotenv

# Load environment variables from the .env file in the config directory
config_path = os.path.join(os.path.dirname(__file__), '..', '..', 'config', '.env')
load_dotenv(dotenv_path=config_path)

def create_connection():
    """
    Creates a connection to the PostgreSQL database server.
    """
    connection = None
    try:
        connection = pg8000.native.Connection(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "5432")),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )
        print("✅ Connection to PostgreSQL DB successful")
        
        # Test a simple query
        record = connection.run("SELECT version();")
        print(f"Server version: {record[0][0]}")

    except Exception as e:
        print(f"❌ The error '{e}' occurred")
    
    return connection

if __name__ == "__main__":
    print("Testing connection to PostgreSQL Server 1...")
    conn = create_connection()
    if conn:
        conn.close()
        print("Connection closed.")
