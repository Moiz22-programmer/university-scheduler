from flask import Flask, render_template, request, jsonify, send_file
from flask_sqlalchemy import SQLAlchemy
from datetime import time, datetime
import pandas as pd
import json
from config import Config
from utils.csp_solver import CSPTimetableSolver
from utils.genetic_algorithm import GeneticTimetableSolver
from utils.export_utils import export_to_pdf

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)

# Database Models
class TimeSlot(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    day = db.Column(db.String(20), nullable=False)
    start_time = db.Column(db.Time, nullable=False)
    end_time = db.Column(db.Time, nullable=False)
    slot_type = db.Column(db.String(20), default='regular')  # regular, exam

class Room(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    capacity = db.Column(db.Integer, nullable=False)
    room_type = db.Column(db.String(20), default='classroom')  # classroom, lab, exam_hall

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), nullable=False, unique=True)
    name = db.Column(db.String(100), nullable=False)
    credit_hours = db.Column(db.Integer, nullable=False)
    course_type = db.Column(db.String(20), default='lecture')  # lecture, lab
    is_active = db.Column(db.Boolean, default=True)

class Faculty(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True)
    unavailable_slots = db.Column(db.Text)  # JSON stored as string

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(20), nullable=False, unique=True)
    name = db.Column(db.String(100), nullable=False)
    current_semester = db.Column(db.Integer, nullable=False)

class Enrollment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    semester = db.Column(db.Integer, nullable=False)
    enrollment_type = db.Column(db.String(20), default='regular')  # regular, repeat, dropped_retake
    student = db.relationship('Student', backref='enrollments')
    course = db.relationship('Course', backref='enrollments')

class ClassSchedule(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    faculty_id = db.Column(db.Integer, db.ForeignKey('faculty.id'), nullable=False)
    room_id = db.Column(db.Integer, db.ForeignKey('room.id'), nullable=False)
    time_slot_id = db.Column(db.Integer, db.ForeignKey('time_slot.id'), nullable=False)
    semester = db.Column(db.Integer, nullable=False)
    course = db.relationship('Course', backref='schedules')
    faculty = db.relationship('Faculty', backref='schedules')
    room = db.relationship('Room', backref='schedules')
    time_slot = db.relationship('TimeSlot', backref='schedules')

class ExamSchedule(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    room_id = db.Column(db.Integer, db.ForeignKey('room.id'), nullable=False)
    time_slot_id = db.Column(db.Integer, db.ForeignKey('time_slot.id'), nullable=False)
    semester = db.Column(db.Integer, nullable=False)
    course = db.relationship('Course', backref='exam_schedules')
    room = db.relationship('Room', backref='exam_schedules')
    time_slot = db.relationship('TimeSlot', backref='exam_schedules')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/admin/setup', methods=['GET', 'POST'])
def admin_setup():
    if request.method == 'POST':
        # Handle time slots setup
        time_slots_data = request.form.get('time_slots')
        # Handle rooms setup
        rooms_data = request.form.get('rooms')
        # Handle courses setup
        courses_data = request.form.get('courses')
        # Handle faculty setup
        faculty_data = request.form.get('faculty')
        
        # Save to database
        # ... implementation details
        
        return jsonify({'message': 'Setup completed successfully'})
    
    return render_template('admin_setup.html')

@app.route('/upload/enrollment', methods=['GET', 'POST'])
def upload_enrollment():
    if request.method == 'POST':
        file = request.files['enrollment_file']
        if file:
            df = pd.read_excel(file)
            
            # Process enrollment data
            for _, row in df.iterrows():
                # Map student external id to FK id
                student_external_id = str(row['student_id'])
                student = Student.query.filter_by(student_id=student_external_id).first()
                if not student:
                    # Skip rows with unknown students
                    continue

                course_id_value = int(row['course_id']) if not pd.isna(row['course_id']) else None
                if course_id_value is None:
                    continue

                enrollment = Enrollment(
                    student_id=student.id,
                    course_id=course_id_value,
                    semester=int(row['semester']),
                    enrollment_type=row.get('enrollment_type', 'regular')
                )
                db.session.add(enrollment)
            
            db.session.commit()
            return jsonify({'message': 'Enrollment data uploaded successfully'})
    
    return render_template('upload_enrollment.html')

@app.route('/generate/timetable', methods=['GET', 'POST'])
def generate_timetable():
    if request.method == 'GET':
        return render_template('generate_timetable.html')

    data = request.json
    algorithm = data.get('algorithm', 'csp')  # 'csp' or 'genetic'
    semester = data.get('semester')
    
    # Get relevant data
    courses = Course.query.filter_by(is_active=True).all()
    rooms = Room.query.all()
    time_slots = TimeSlot.query.all()
    faculty = Faculty.query.all()
    enrollments = Enrollment.query.filter_by(semester=semester).all()
    
    if algorithm == 'csp':
        solver = CSPTimetableSolver(courses, rooms, time_slots, faculty, enrollments)
        solved = solver.solve()
        if not solved:
            return jsonify({'error': 'No feasible timetable found'}), 400
        solution = solver.get_solution()
    else:
        solver = GeneticTimetableSolver(courses, rooms, time_slots, faculty, enrollments)
        solution = solver.evolve()
    
    # Save solution to database
    for course_id, assignment in solution.items():
        class_schedule = ClassSchedule(
            course_id=course_id,
            faculty_id=assignment['faculty'].id,
            room_id=assignment['room'].id,
            time_slot_id=assignment['time_slot'].id,
            semester=semester
        )
        db.session.add(class_schedule)
    
    db.session.commit()
    
    return jsonify({'message': 'Timetable generated successfully', 'solution': len(solution)})

@app.route('/timetable/student/<student_id>')
def student_timetable(student_id):
    student = Student.query.filter_by(student_id=student_id).first_or_404()
    enrollments = Enrollment.query.filter_by(student_id=student.id).all()
    
    timetable = []
    for enrollment in enrollments:
        schedule = ClassSchedule.query.filter_by(course_id=enrollment.course_id).first()
        if schedule:
            timetable.append({
                'course_code': schedule.course.code,
                'course_name': schedule.course.name,
                'day': schedule.time_slot.day,
                'time': f"{schedule.time_slot.start_time.strftime('%H:%M')} - {schedule.time_slot.end_time.strftime('%H:%M')}",
                'room': schedule.room.name,
                'faculty': schedule.faculty.name
            })
    
    return render_template('student_timetable.html', 
                         student=student, 
                         timetable=timetable)

@app.route('/export/timetable/<format_type>')
def export_timetable(format_type):
    semester = request.args.get('semester')
    schedules = ClassSchedule.query.filter_by(semester=semester).all()
    
    if format_type == 'excel':
        return export_to_excel(schedules, semester)
    elif format_type == 'pdf':
        pdf_buffer = export_to_pdf(schedules, semester)
        return send_file(
            pdf_buffer,
            as_attachment=True,
            download_name=f"timetable_semester_{semester}.pdf",
            mimetype='application/pdf'
        )
    
    return jsonify({'error': 'Invalid format'})

def export_to_excel(schedules, semester):
    # Create Excel file using pandas
    data = []
    for schedule in schedules:
        data.append({
            'Course Code': schedule.course.code,
            'Course Name': schedule.course.name,
            'Day': schedule.time_slot.day,
            'Time': f"{schedule.time_slot.start_time} - {schedule.time_slot.end_time}",
            'Room': schedule.room.name,
            'Faculty': schedule.faculty.name
        })
    
    df = pd.DataFrame(data)
    filename = f'timetable_semester_{semester}.xlsx'
    df.to_excel(filename, index=False)
    
    return send_file(filename, as_attachment=True)

@app.route('/analytics')
def analytics():
    # Room utilization
    rooms = Room.query.all()
    room_utilization = []
    for room in rooms:
        used_slots = len(room.schedules)
        total_slots = len(TimeSlot.query.all())
        utilization = (used_slots / total_slots) * 100 if total_slots > 0 else 0
        room_utilization.append({
            'room': room.name,
            'utilization': round(utilization, 2)
        })
    
    # Faculty workload
    faculty = Faculty.query.all()
    faculty_workload = []
    for fac in faculty:
        workload = len(fac.schedules)
        faculty_workload.append({
            'faculty': fac.name,
            'workload': workload
        })
    
    return render_template('analytics.html',
                         room_utilization=room_utilization,
                         faculty_workload=faculty_workload)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)