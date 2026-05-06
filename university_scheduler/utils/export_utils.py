"""CSV and Excel export utilities for timetables and reports."""
import os
from datetime import datetime
import pandas as pd
from io import BytesIO


def export_section_timetable_csv(section_id: int) -> str:
    """Export section timetable to CSV and return file path."""
    from models.academic import Section
    from models.schedule import TimetableEntry
    
    section = Section.query.get(section_id)
    if not section:
        raise ValueError(f"Section {section_id} not found")
    
    entries = TimetableEntry.query.filter_by(section_id=section.id).order_by(
        TimetableEntry.day_of_week, TimetableEntry.start_time
    ).all()
    
    # Prepare data
    data = []
    for entry in entries:
        data.append({
            'Day': entry.day_of_week,
            'Start Time': entry.start_time.strftime('%H:%M'),
            'End Time': entry.end_time.strftime('%H:%M'),
            'Course Code': entry.course.code,
            'Course Name': entry.course.name,
            'Teacher': entry.teacher.full_name,
            'Room': f"{entry.room.building.code}-{entry.room.room_number}",
            'Is Lab': 'Yes' if getattr(entry, 'is_lab', False) else 'No'
        })
    
    df = pd.DataFrame(data)
    
    # Create CSV file
    filename = f"section_{section_id}_timetable_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    filepath = os.path.join(os.path.abspath("."), filename)
    df.to_csv(filepath, index=False)
    
    return filepath


def export_section_timetable_excel(section_id: int) -> str:
    """Export section timetable to Excel and return file path."""
    from models.academic import Section
    from models.schedule import TimetableEntry
    
    section = Section.query.get(section_id)
    if not section:
        raise ValueError(f"Section {section_id} not found")
    
    entries = TimetableEntry.query.filter_by(section_id=section.id).order_by(
        TimetableEntry.day_of_week, TimetableEntry.start_time
    ).all()
    
    # Prepare data
    data = []
    for entry in entries:
        data.append({
            'Day': entry.day_of_week,
            'Start Time': entry.start_time.strftime('%H:%M'),
            'End Time': entry.end_time.strftime('%H:%M'),
            'Course Code': entry.course.code,
            'Course Name': entry.course.name,
            'Teacher': entry.teacher.full_name,
            'Room': f"{entry.room.building.code}-{entry.room.room_number}",
            'Is Lab': 'Yes' if getattr(entry, 'is_lab', False) else 'No'
        })
    
    df = pd.DataFrame(data)
    
    # Create Excel file
    filename = f"section_{section_id}_timetable_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    filepath = os.path.join(os.path.abspath("."), filename)
    
    with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Timetable', index=False)
        
        # Get the workbook and worksheet
        workbook = writer.book
        worksheet = writer.sheets['Timetable']
        
        # Auto-adjust column widths
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(cell.value)
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            worksheet.column_dimensions[column_letter].width = adjusted_width
    
    return filepath


def export_teacher_timetable_csv(teacher_id: int) -> str:
    """Export teacher timetable to CSV and return file path."""
    from models.academic import Teacher
    from models.schedule import TimetableEntry
    
    teacher = Teacher.query.get(teacher_id)
    if not teacher:
        raise ValueError(f"Teacher {teacher_id} not found")
    
    entries = TimetableEntry.query.filter_by(teacher_id=teacher.id).order_by(
        TimetableEntry.day_of_week, TimetableEntry.start_time
    ).all()
    
    # Prepare data
    data = []
    for entry in entries:
        data.append({
            'Day': entry.day_of_week,
            'Start Time': entry.start_time.strftime('%H:%M'),
            'End Time': entry.end_time.strftime('%H:%M'),
            'Course Code': entry.course.code,
            'Course Name': entry.course.name,
            'Section': entry.section.name,
            'Room': f"{entry.room.building.code}-{entry.room.room_number}",
            'Is Lab': 'Yes' if getattr(entry, 'is_lab', False) else 'No'
        })
    
    df = pd.DataFrame(data)
    
    # Create CSV file
    filename = f"teacher_{teacher_id}_timetable_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    filepath = os.path.join(os.path.abspath("."), filename)
    df.to_csv(filepath, index=False)
    
    return filepath


def export_teacher_timetable_excel(teacher_id: int) -> str:
    """Export teacher timetable to Excel and return file path."""
    from models.academic import Teacher
    from models.schedule import TimetableEntry
    
    teacher = Teacher.query.get(teacher_id)
    if not teacher:
        raise ValueError(f"Teacher {teacher_id} not found")
    
    entries = TimetableEntry.query.filter_by(teacher_id=teacher.id).order_by(
        TimetableEntry.day_of_week, TimetableEntry.start_time
    ).all()
    
    # Prepare data
    data = []
    for entry in entries:
        data.append({
            'Day': entry.day_of_week,
            'Start Time': entry.start_time.strftime('%H:%M'),
            'End Time': entry.end_time.strftime('%H:%M'),
            'Course Code': entry.course.code,
            'Course Name': entry.course.name,
            'Section': entry.section.name,
            'Room': f"{entry.room.building.code}-{entry.room.room_number}",
            'Is Lab': 'Yes' if getattr(entry, 'is_lab', False) else 'No'
        })
    
    df = pd.DataFrame(data)
    
    # Create Excel file
    filename = f"teacher_{teacher_id}_timetable_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    filepath = os.path.join(os.path.abspath("."), filename)
    
    with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Timetable', index=False)
        
        # Get the workbook and worksheet
        workbook = writer.book
        worksheet = writer.sheets['Timetable']
        
        # Auto-adjust column widths
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(cell.value)
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            worksheet.column_dimensions[column_letter].width = adjusted_width
    
    return filepath


def export_room_timetable_csv(room_id: int) -> str:
    """Export room timetable to CSV and return file path."""
    from models.university import Room
    from models.schedule import TimetableEntry
    
    room = Room.query.get(room_id)
    if not room:
        raise ValueError(f"Room {room_id} not found")
    
    entries = TimetableEntry.query.filter_by(room_id=room.id).order_by(
        TimetableEntry.day_of_week, TimetableEntry.start_time
    ).all()
    
    # Prepare data
    data = []
    for entry in entries:
        data.append({
            'Day': entry.day_of_week,
            'Start Time': entry.start_time.strftime('%H:%M'),
            'End Time': entry.end_time.strftime('%H:%M'),
            'Course Code': entry.course.code,
            'Course Name': entry.course.name,
            'Section': entry.section.name,
            'Teacher': entry.teacher.full_name,
            'Is Lab': 'Yes' if getattr(entry, 'is_lab', False) else 'No'
        })
    
    df = pd.DataFrame(data)
    
    # Create CSV file
    filename = f"room_{room_id}_timetable_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    filepath = os.path.join(os.path.abspath("."), filename)
    df.to_csv(filepath, index=False)
    
    return filepath


def export_room_timetable_excel(room_id: int) -> str:
    """Export room timetable to Excel and return file path."""
    from models.university import Room
    from models.schedule import TimetableEntry
    
    room = Room.query.get(room_id)
    if not room:
        raise ValueError(f"Room {room_id} not found")
    
    entries = TimetableEntry.query.filter_by(room_id=room.id).order_by(
        TimetableEntry.day_of_week, TimetableEntry.start_time
    ).all()
    
    # Prepare data
    data = []
    for entry in entries:
        data.append({
            'Day': entry.day_of_week,
            'Start Time': entry.start_time.strftime('%H:%M'),
            'End Time': entry.end_time.strftime('%H:%M'),
            'Course Code': entry.course.code,
            'Course Name': entry.course.name,
            'Section': entry.section.name,
            'Teacher': entry.teacher.full_name,
            'Is Lab': 'Yes' if getattr(entry, 'is_lab', False) else 'No'
        })
    
    df = pd.DataFrame(data)
    
    # Create Excel file
    filename = f"room_{room_id}_timetable_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    filepath = os.path.join(os.path.abspath("."), filename)
    
    with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Timetable', index=False)
        
        # Get the workbook and worksheet
        workbook = writer.book
        worksheet = writer.sheets['Timetable']
        
        # Auto-adjust column widths
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(cell.value)
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            worksheet.column_dimensions[column_letter].width = adjusted_width
    
    return filepath
