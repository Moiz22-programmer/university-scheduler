import pymysql

def create_database():
    try:
        # Connect to MySQL server (default XAMPP settings)
        conn = pymysql.connect(
            host='localhost',
            user='root',
            password=''
        )
        cursor = conn.cursor()
        
        # Create database if it doesn't exist
        cursor.execute("CREATE DATABASE IF NOT EXISTS university_scheduler")
        print("✅ Database 'university_scheduler' checked/created successfully.")
        
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"❌ Error creating database: {e}")
        print("Make sure XAMPP (MySQL) is running!")

if __name__ == "__main__":
    create_database()
