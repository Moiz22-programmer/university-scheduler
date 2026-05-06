from flask import Blueprint, render_template, request
from flask_login import login_required

from models.academic import Section, Department
from models.schedule import TimetableEntry
from models.university import Room
from models.academic import Teacher
from utils.auth import require_admin


schedule_bp = Blueprint("schedule", __name__, template_folder="../templates/schedule")


@schedule_bp.route("/generator")
@login_required
def generator():
    require_admin()
    departments = Department.query.all()
    return render_template("schedule/generator.html", departments=departments)


@schedule_bp.route("/viewer")
@login_required
def viewer():
    view_type = request.args.get("type", "section")
    sections = Section.query.all()
    teachers = Teacher.query.all()
    rooms = Room.query.all()
    
    return render_template("schedule/viewer.html", 
                         view_type=view_type,
                         sections=sections,
                         teachers=teachers,
                         rooms=rooms)


@schedule_bp.route("/section/<int:section_id>")
@login_required
def section_view(section_id):
    section = Section.query.get_or_404(section_id)
    entries = (
        TimetableEntry.query.filter_by(section_id=section.id)
        .order_by(TimetableEntry.day_of_week, TimetableEntry.start_time)
        .all()
    )
    return render_template("schedule/section_view.html", section=section, entries=entries)


@schedule_bp.route("/teacher/<int:teacher_id>")
@login_required
def teacher_view(teacher_id):
    teacher = Teacher.query.get_or_404(teacher_id)
    entries = (
        TimetableEntry.query.filter_by(teacher_id=teacher.id)
        .order_by(TimetableEntry.day_of_week, TimetableEntry.start_time)
        .all()
    )
    return render_template("schedule/teacher_view.html", teacher=teacher, entries=entries)


@schedule_bp.route("/room/<int:room_id>")
@login_required
def room_view(room_id):
    room = Room.query.get_or_404(room_id)
    entries = (
        TimetableEntry.query.filter_by(room_id=room.id)
        .order_by(TimetableEntry.day_of_week, TimetableEntry.start_time)
        .all()
    )
    return render_template("schedule/room_view.html", room=room, entries=entries)


@schedule_bp.route("/exams")
@login_required
def exams():
    require_admin()
    from models.schedule import ExamSchedule
    exams = ExamSchedule.query.all()
    return render_template("schedule/exams.html", exams=exams)
