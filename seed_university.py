import sys
import os

# Add the package directory to sys.path
sys.path.append(os.path.join(os.getcwd(), 'university_scheduler'))

from app import create_app, db
from models.university import University

app = create_app()

with app.app_context():
    if not University.query.first():
        print("Seeding default university...")
        uni = University(
            name="My University",
            total_student_capacity=1000,
            working_days="MON,TUE,WED,THU,FRI"
        )
        db.session.add(uni)
        db.session.commit()
        print("University seeded successfully!")
    else:
        print("University already exists.")
