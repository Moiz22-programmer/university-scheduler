import sys
import os

# Add the university_scheduler directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'university_scheduler'))

from app import create_app
from extensions import db
from models.user import User

def verify_user():
    app = create_app()
    with app.app_context():
        # Check if admin exists
        admin = User.query.filter_by(email="admin@university.edu").first()
        if admin:
            print(f"✅ User found: {admin.username}")
            print(f"Role: '{admin.role}'")
            if admin.check_password("password123"):
                print("✅ Password check: PASSED")
            else:
                print("❌ Password check: FAILED")
        else:
            print("❌ User 'admin@university.edu' NOT found in database!")

if __name__ == "__main__":
    verify_user()
