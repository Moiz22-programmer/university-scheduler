import sys
import os

# Add the package directory to sys.path so we can import 'app' and 'models' directly
sys.path.append(os.path.join(os.getcwd(), 'university_scheduler'))

from app import create_app, db
from models.user import User

app = create_app()

with app.app_context():
    print("Dropping all tables...")
    db.drop_all()
    
    print("Creating all tables...")
    db.create_all()
    
    print("Creating admin user...")
    admin = User(
        username='admin',
        email='admin@university.edu',
        role='ADMIN'
    )
    admin.set_password('password123')
    db.session.add(admin)
    db.session.commit()
    
    print("Database reset successfully!")
    print("Admin credentials:")
    print("Email: admin@university.edu")
    print("Password: password123")
