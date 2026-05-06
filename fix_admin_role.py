import sys
import os

# Add the university_scheduler directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'university_scheduler'))

from app import create_app
from extensions import db
from models.user import User

from sqlalchemy import text

def fix_admin_role():
    app = create_app()
    with app.app_context():
        # Use raw SQL to force update
        try:
            # Alter column to be sure
            print("--- Altering Column ---")
            db.session.execute(text("ALTER TABLE users MODIFY COLUMN role VARCHAR(50)"))
            db.session.commit()
            print("✅ Altered column to VARCHAR(50)")

            db.session.execute(text("UPDATE users SET role='ADMIN' WHERE email='admin@university.edu'"))
            db.session.commit()
            print("✅ Executed raw SQL update.")
            
            # Verify
            result = db.session.execute(text("SELECT role FROM users WHERE email='admin@university.edu'")).scalar()
            print(f"✅ Verified Role in DB: '{result}'")
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    fix_admin_role()
