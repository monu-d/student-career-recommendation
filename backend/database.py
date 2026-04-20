"""
Database connection and helper functions for PENGYPATH backend
"""
from mysql.connector import pooling, Error
from config import Config


# Global connection pool
pool = None


def init_db():
    """Initialize database connection pool"""
    global pool
    try:
        pool = pooling.MySQLConnectionPool(**Config.get_db_config())
        print("Database connection pool initialized successfully")
        return True
    except Error as e:
        print(f"Database connection pool initialization failed: {e}")
        pool = None
        return False


def get_connection():
    """Get a database connection from the pool"""
    global pool
    if pool is None:
        init_db()
    return pool.get_connection()


def execute_query(query, params=None, fetch=True, dictionary=False):
    """
    Execute a database query with error handling
    
    Args:
        query: SQL query string
        params: Query parameters tuple
        fetch: Whether to fetch results
        dictionary: Whether to return results as dictionaries
    
    Returns:
        Query results or affected rows count
    """
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=dictionary)
        cursor.execute(query, params or ())
        
        if fetch:
            result = cursor.fetchall()
        else:
            result = cursor.rowcount
            conn.commit()
        
        cursor.close()
        conn.close()
        return result
    except Error as e:
        print(f"❌ Database query error: {e}")
        raise e


def execute_insert(query, params):
    """Execute an INSERT query and return the last insert ID"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        last_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return last_id
    except Error as e:
        print(f"❌ Database insert error: {e}")
        conn.rollback()
        raise e


def execute_update(query, params):
    """Execute an UPDATE query and return affected rows count"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        affected_rows = cursor.rowcount
        cursor.close()
        conn.close()
        return affected_rows
    except Error as e:
        print(f"❌ Database update error: {e}")
        conn.rollback()
        raise e


def execute_delete(query, params):
    """Execute a DELETE query and return affected rows count"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        affected_rows = cursor.rowcount
        cursor.close()
        conn.close()
        return affected_rows
    except Error as e:
        print(f"❌ Database delete error: {e}")
        conn.rollback()
        raise e
