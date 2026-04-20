"""
Add source column to career_recommendations table
"""
import mysql.connector
import os

def add_source_column():
    """Add source column to career_recommendations table"""
    
    connection = None
    cursor = None
    
    try:
        # Connect to MySQL database
        connection = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', 'root'),
            database=os.getenv('DB_NAME', 'pengypath_db')
        )
        cursor = connection.cursor()
        
        # Check if column already exists
        cursor.execute("SHOW COLUMNS FROM career_recommendations LIKE 'source'")
        column_exists = cursor.fetchone()
        
        if not column_exists:
            # Add source column
            alter_table = """
            ALTER TABLE career_recommendations 
            ADD COLUMN source VARCHAR(20) DEFAULT 'manual'
            """
            cursor.execute(alter_table)
            print("✓ Added source column to career_recommendations table")
        else:
            print("✓ Source column already exists in career_recommendations table")
        
        # Commit changes
        connection.commit()
        print("✓ Database update completed successfully")
        
    except mysql.connector.Error as e:
        print(f"❌ Database error: {e}")
        if connection:
            connection.rollback()
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()

if __name__ == "__main__":
    add_source_column()
