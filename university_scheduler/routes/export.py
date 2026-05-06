from flask import Blueprint, send_file, request, jsonify

from utils.pdf_generator import (
    generate_section_timetable_pdf,
    generate_teacher_timetable_pdf,
    generate_room_timetable_pdf
)
from utils.export_utils import (
    export_section_timetable_csv,
    export_section_timetable_excel,
    export_teacher_timetable_csv,
    export_teacher_timetable_excel,
    export_room_timetable_csv,
    export_room_timetable_excel
)


export_bp = Blueprint("export", __name__)


# ========== SECTION TIMETABLE EXPORTS ==========

@export_bp.route("/timetable/pdf")
def export_timetable_pdf():
    """Export section timetable as PDF."""
    section_id = request.args.get("section_id", type=int)
    if not section_id:
        return {"error": "section_id required"}, 400

    try:
        pdf_path = generate_section_timetable_pdf(section_id)
        return send_file(pdf_path, as_attachment=True, download_name=f"section_{section_id}_timetable.pdf")
    except Exception as e:
        return {"error": str(e)}, 500


@export_bp.route("/timetable/csv")
def export_timetable_csv():
    """Export section timetable as CSV."""
    section_id = request.args.get("section_id", type=int)
    if not section_id:
        return {"error": "section_id required"}, 400

    try:
        csv_path = export_section_timetable_csv(section_id)
        return send_file(csv_path, as_attachment=True, download_name=f"section_{section_id}_timetable.csv")
    except Exception as e:
        return {"error": str(e)}, 500


@export_bp.route("/timetable/excel")
def export_timetable_excel():
    """Export section timetable as Excel."""
    section_id = request.args.get("section_id", type=int)
    if not section_id:
        return {"error": "section_id required"}, 400

    try:
        excel_path = export_section_timetable_excel(section_id)
        return send_file(excel_path, as_attachment=True, download_name=f"section_{section_id}_timetable.xlsx")
    except Exception as e:
        return {"error": str(e)}, 500


# ========== TEACHER TIMETABLE EXPORTS ==========

@export_bp.route("/teacher/pdf")
def export_teacher_pdf():
    """Export teacher timetable as PDF."""
    teacher_id = request.args.get("teacher_id", type=int)
    if not teacher_id:
        return {"error": "teacher_id required"}, 400

    try:
        pdf_path = generate_teacher_timetable_pdf(teacher_id)
        return send_file(pdf_path, as_attachment=True, download_name=f"teacher_{teacher_id}_timetable.pdf")
    except Exception as e:
        return {"error": str(e)}, 500


@export_bp.route("/teacher/csv")
def export_teacher_csv():
    """Export teacher timetable as CSV."""
    teacher_id = request.args.get("teacher_id", type=int)
    if not teacher_id:
        return {"error": "teacher_id required"}, 400

    try:
        csv_path = export_teacher_timetable_csv(teacher_id)
        return send_file(csv_path, as_attachment=True, download_name=f"teacher_{teacher_id}_timetable.csv")
    except Exception as e:
        return {"error": str(e)}, 500


@export_bp.route("/teacher/excel")
def export_teacher_excel():
    """Export teacher timetable as Excel."""
    teacher_id = request.args.get("teacher_id", type=int)
    if not teacher_id:
        return {"error": "teacher_id required"}, 400

    try:
        excel_path = export_teacher_timetable_excel(teacher_id)
        return send_file(excel_path, as_attachment=True, download_name=f"teacher_{teacher_id}_timetable.xlsx")
    except Exception as e:
        return {"error": str(e)}, 500


# ========== ROOM TIMETABLE EXPORTS ==========

@export_bp.route("/room/pdf")
def export_room_pdf():
    """Export room timetable as PDF."""
    room_id = request.args.get("room_id", type=int)
    if not room_id:
        return {"error": "room_id required"}, 400

    try:
        pdf_path = generate_room_timetable_pdf(room_id)
        return send_file(pdf_path, as_attachment=True, download_name=f"room_{room_id}_timetable.pdf")
    except Exception as e:
        return {"error": str(e)}, 500


@export_bp.route("/room/csv")
def export_room_csv():
    """Export room timetable as CSV."""
    room_id = request.args.get("room_id", type=int)
    if not room_id:
        return {"error": "room_id required"}, 400

    try:
        csv_path = export_room_timetable_csv(room_id)
        return send_file(csv_path, as_attachment=True, download_name=f"room_{room_id}_timetable.csv")
    except Exception as e:
        return {"error": str(e)}, 500


@export_bp.route("/room/excel")
def export_room_excel():
    """Export room timetable as Excel."""
    room_id = request.args.get("room_id", type=int)
    if not room_id:
        return {"error": "room_id required"}, 400

    try:
        excel_path = export_room_timetable_excel(room_id)
        return send_file(excel_path, as_attachment=True, download_name=f"room_{room_id}_timetable.xlsx")
    except Exception as e:
        return {"error": str(e)}, 500
