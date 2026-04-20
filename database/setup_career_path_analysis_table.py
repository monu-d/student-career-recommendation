"""
Setup script for career_path_analysis table
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

from database import execute_query, execute_insert

def setup_career_path_analysis_table():
    """Create career_path_analysis table if it doesn't exist"""
    
    create_table_query = """
    CREATE TABLE IF NOT EXISTS career_path_analysis (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        technical_skills TEXT,
        soft_skills TEXT,
        career_paths TEXT NOT NULL,
        profile_data TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
    """
    
    try:
        execute_query(create_table_query)
        print("✅ career_path_analysis table created successfully")
        return True
    except Exception as e:
        print(f"❌ Error creating career_path_analysis table: {e}")
        return False

if __name__ == "__main__":
    print("Setting up career_path_analysis table...")
    setup_career_path_analysis_table()
