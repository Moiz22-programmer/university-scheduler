import sys
import os

# Add the university_scheduler directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'university_scheduler'))

from app import create_app
from extensions import db
from models.user import User

def create_admin_user():
    app = create_app()
    with app.app_context():
        # Check if admin already exists
        existing_admin = User.query.filter_by(email="admin@university.edu").first()
        if existing_admin:
            print("✅ Admin user already exists!")
            print("Email: admin@university.edu")
            print("Password: password123")
            return

        # Create new admin user
        admin = User(
            email="admin@university.edu",
            username="admin",
            role="ADMIN",
            is_active=True
        )
        admin.set_password("password123")
        
        db.session.add(admin)
        db.session.commit()
        
        print("✅ Admin user created successfully!")
        print("Email: admin@university.edu")
        print("Password: password123")

if __name__ == "__main__":
    create_admin_user()
