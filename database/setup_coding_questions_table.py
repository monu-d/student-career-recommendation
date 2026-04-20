"""
Setup script for coding questions database tables
"""

import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def setup_coding_questions_tables():
    """Create tables for coding questions and user progress"""
    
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
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create coding_questions table
            create_questions_table = """
            CREATE TABLE IF NOT EXISTS coding_questions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                question_text TEXT NOT NULL,
                difficulty VARCHAR(20) DEFAULT 'medium',
                category VARCHAR(50) DEFAULT 'general',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
            cursor.execute(create_questions_table)
            print("✓ Created coding_questions table")
            
            # Create user_question_progress table
            create_progress_table = """
            CREATE TABLE IF NOT EXISTS user_question_progress (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                question_id INT NOT NULL,
                completed BOOLEAN DEFAULT FALSE,
                score DECIMAL(5,2),
                submitted_code TEXT,
                feedback TEXT,
                submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE KEY (user_id, question_id)
            )
            """
            cursor.execute(create_progress_table)
            print("✓ Created user_question_progress table")
            
            # Create user_current_question table
            create_current_question_table = """
            CREATE TABLE IF NOT EXISTS user_current_question (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                question_id INT NOT NULL,
                assigned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE KEY (user_id)
            )
            """
            cursor.execute(create_current_question_table)
            print("✓ Created user_current_question table")
            
            # Insert 50 coding questions
            questions = [
                "Check whether a number is an Armstrong number",
                "Check whether a number is a palindrome",
                "Find the sum of digits of a number",
                "Reverse a number",
                "Check whether a number is prime",
                "Print all prime numbers in a given range",
                "Find factorial of a number",
                "Generate Fibonacci series up to N terms",
                "Check whether a number is a perfect number",
                "Find GCD (HCF) of two numbers",
                "Find LCM of two numbers",
                "Check whether a number is a strong number",
                "Find the largest digit in a number",
                "Count number of digits in a number",
                "Check whether a number is a Harshad (Niven) number",
                "Check whether a string is a palindrome",
                "Count vowels and consonants in a string",
                "Reverse a string",
                "Check whether two strings are anagrams",
                "Remove duplicate characters from a string",
                "Find the frequency of each character",
                "Find the first non-repeating character",
                "Count words in a sentence",
                "Find the longest word in a sentence",
                "Remove all spaces from a string",
                "Print pyramid pattern using stars",
                "Print inverted pyramid pattern",
                "Print Floyd's triangle",
                "Print Pascal's triangle",
                "Print diamond pattern",
                "Find the largest element in an array",
                "Find the second largest element",
                "Check whether a year is a leap year",
                "Find the sum of first N natural numbers",
                "Check whether a number is even or odd",
                "Convert decimal to binary",
                "Convert binary to decimal",
                "Find power of a number (without built-in functions)",
                "Check whether a character is uppercase or lowercase",
                "Find ASCII value of a character",
                "Calculate compound interest",
                "Find roots of a quadratic equation",
                "Reverse an array",
                "Sort an array using bubble sort",
                "Find duplicate elements in an array",
                "Remove duplicates from an array",
                "Find the sum of all elements",
                "Count even and odd numbers",
                "Find the missing number in an array",
                "Find the intersection of two arrays"
            ]
            
            # Check if questions already exist
            cursor.execute("SELECT COUNT(*) FROM coding_questions")
            count = cursor.fetchone()[0]
            
            if count == 0:
                # Insert questions
                insert_query = "INSERT INTO coding_questions (question_text, difficulty) VALUES (%s, %s)"
                for i, question in enumerate(questions, 1):
                    difficulty = 'easy' if i <= 15 else 'medium' if i <= 35 else 'hard'
                    cursor.execute(insert_query, (question, difficulty))
                print(f"✓ Inserted {len(questions)} coding questions")
            else:
                print(f"✓ Questions already exist ({count} questions)")
            
            connection.commit()
            print("\n✅ Database setup completed successfully!")
            
    except Error as e:
        print(f"❌ Error: {e}")
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()

if __name__ == "__main__":
    setup_coding_questions_tables()
