"""
Setup table for storing coding assessment scores
"""
import mysql.connector
import os

def setup_coding_assessment_scores_table():
    """Create table for storing coding assessment scores"""
    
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
        
        # Create coding_assessment_scores table
        create_scores_table = """
        CREATE TABLE IF NOT EXISTS coding_assessment_scores (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT NOT NULL,
            overall_score DECIMAL(5,2) NOT NULL,
            correctness_score DECIMAL(5,2) NOT NULL,
            efficiency_score DECIMAL(5,2) NOT NULL,
            style_score DECIMAL(5,2) NOT NULL,
            errors TEXT,
            warnings TEXT,
            suggestions TEXT,
            submitted_code TEXT,
            question_text TEXT,
            language VARCHAR(50) DEFAULT 'python',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            UNIQUE KEY (user_id)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """
        cursor.execute(create_scores_table)
        print("✓ Created coding_assessment_scores table")
        
        # Commit changes
        connection.commit()
        print("✓ Database setup completed successfully")
        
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
    setup_coding_assessment_scores_table()
