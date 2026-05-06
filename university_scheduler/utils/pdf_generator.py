"""PDF generation utilities for timetables and reports."""
import os
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT


def generate_section_timetable_pdf(section_id: int) -> str:
    """Generate a PDF for a section timetable and return file path."""
    from models.academic import Section
    from models.schedule import TimetableEntry
    
    section = Section.query.get(section_id)
    if not section:
        raise ValueError(f"Section {section_id} not found")
    
    entries = TimetableEntry.query.filter_by(section_id=section.id).order_by(
        TimetableEntry.day_of_week, TimetableEntry.start_time
    ).all()
    
    # Create PDF file
    filename = f"section_{section_id}_timetable_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    filepath = os.path.join(os.path.abspath("."), filename)
    
    doc = SimpleDocTemplate(filepath, pagesize=landscape(A4))
    elements = []
    
    # Styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#004b8d'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    # Title
    title_text = f"Timetable: {section.batch.program.name} - {section.batch.name} - Section {section.name}"
    title = Paragraph(title_text, title_style)
    elements.append(title)
    elements.append(Spacer(1, 0.2*inch))
    
    # Create timetable data
    days = ['MON', 'TUE', 'WED', 'THU', 'FRI']
    time_slots = [
        ('8:30 - 9:55', '08:30'),
        ('9:55 - 11:20', '09:55'),
        ('11:20 - 12:45', '11:20'),
        ('12:45 - 1:40', 'BREAK'),
        ('1:40 - 3:05', '13:40'),
        ('3:05 - 4:30', '15:05')
    ]
    
    # Build table data
    data = [['Time'] + days]
    
    for time_label, time_key in time_slots:
        if time_key == 'BREAK':
            row = [time_label, 'Break / Prayer Time', '', '', '', '']
            data.append(row)
        else:
            row = [time_label]
            for day in days:
                cell_content = ''
                for entry in entries:
                    if entry.day_of_week == day and entry.start_time.strftime('%H:%M') == time_key:
                        cell_content = f"{entry.course.code}\n{entry.course.name}\n{entry.teacher.full_name}\n{entry.room.building.code}-{entry.room.room_number}"
                        break
                row.append(cell_content)
            data.append(row)
    
    # Create table
    table = Table(data, colWidths=[1.2*inch, 1.8*inch, 1.8*inch, 1.8*inch, 1.8*inch, 1.8*inch])
    
    # Style table
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#004b8d')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (0, -1), colors.HexColor('#f1f5f9')),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#cbd5e1')),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('TOPPADDING', (0, 1), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    
    # Highlight break row
    for i, (_, time_key) in enumerate(time_slots):
        if time_key == 'BREAK':
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, i+1), (-1, i+1), colors.HexColor('#ffb703')),
                ('SPAN', (1, i+1), (-1, i+1)),
            ]))
    
    elements.append(table)
    
    # Footer
    elements.append(Spacer(1, 0.3*inch))
    footer_style = ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, textColor=colors.grey)
    footer_text = f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | SmartTimetable AI"
    footer = Paragraph(footer_text, footer_style)
    elements.append(footer)
    
    # Build PDF
    doc.build(elements)
    return filepath


def generate_teacher_timetable_pdf(teacher_id: int) -> str:
    """Generate a PDF for a teacher's timetable and return file path."""
    from models.academic import Teacher
    from models.schedule import TimetableEntry
    
    teacher = Teacher.query.get(teacher_id)
    if not teacher:
        raise ValueError(f"Teacher {teacher_id} not found")
    
    entries = TimetableEntry.query.filter_by(teacher_id=teacher.id).order_by(
        TimetableEntry.day_of_week, TimetableEntry.start_time
    ).all()
    
    # Create PDF file
    filename = f"teacher_{teacher_id}_timetable_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    filepath = os.path.join(os.path.abspath("."), filename)
    
    doc = SimpleDocTemplate(filepath, pagesize=landscape(A4))
    elements = []
    
    # Styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#004b8d'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    # Title
    title_text = f"Timetable: {teacher.full_name} ({teacher.department.code})"
    title = Paragraph(title_text, title_style)
    elements.append(title)
    elements.append(Spacer(1, 0.2*inch))
    
    # Create timetable data
    days = ['MON', 'TUE', 'WED', 'THU', 'FRI']
    time_slots = [
        ('8:30 - 9:55', '08:30'),
        ('9:55 - 11:20', '09:55'),
        ('11:20 - 12:45', '11:20'),
        ('12:45 - 1:40', 'BREAK'),
        ('1:40 - 3:05', '13:40'),
        ('3:05 - 4:30', '15:05')
    ]
    
    # Build table data
    data = [['Time'] + days]
    
    for time_label, time_key in time_slots:
        if time_key == 'BREAK':
            row = [time_label, 'Break / Prayer Time', '', '', '', '']
            data.append(row)
        else:
            row = [time_label]
            for day in days:
                cell_content = ''
                for entry in entries:
                    if entry.day_of_week == day and entry.start_time.strftime('%H:%M') == time_key:
                        cell_content = f"{entry.course.code}\n{entry.course.name}\nSection {entry.section.name}\n{entry.room.building.code}-{entry.room.room_number}"
                        break
                row.append(cell_content)
            data.append(row)
    
    # Create table
    table = Table(data, colWidths=[1.2*inch, 1.8*inch, 1.8*inch, 1.8*inch, 1.8*inch, 1.8*inch])
    
    # Style table
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#004b8d')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (0, -1), colors.HexColor('#f1f5f9')),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#cbd5e1')),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('TOPPADDING', (0, 1), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    
    # Highlight break row
    for i, (_, time_key) in enumerate(time_slots):
        if time_key == 'BREAK':
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, i+1), (-1, i+1), colors.HexColor('#ffb703')),
                ('SPAN', (1, i+1), (-1, i+1)),
            ]))
    
    elements.append(table)
    
    # Footer
    elements.append(Spacer(1, 0.3*inch))
    footer_style = ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, textColor=colors.grey)
    footer_text = f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | SmartTimetable AI"
    footer = Paragraph(footer_text, footer_style)
    elements.append(footer)
    
    # Build PDF
    doc.build(elements)
    return filepath


def generate_room_timetable_pdf(room_id: int) -> str:
    """Generate a PDF for a room's timetable and return file path."""
    from models.university import Room
    from models.schedule import TimetableEntry
    
    room = Room.query.get(room_id)
    if not room:
        raise ValueError(f"Room {room_id} not found")
    
    entries = TimetableEntry.query.filter_by(room_id=room.id).order_by(
        TimetableEntry.day_of_week, TimetableEntry.start_time
    ).all()
    
    # Create PDF file
    filename = f"room_{room_id}_timetable_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    filepath = os.path.join(os.path.abspath("."), filename)
    
    doc = SimpleDocTemplate(filepath, pagesize=landscape(A4))
    elements = []
    
    # Styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#004b8d'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    # Title
    title_text = f"Timetable: {room.building.code} - {room.room_number} (Capacity: {room.capacity})"
    title = Paragraph(title_text, title_style)
    elements.append(title)
    elements.append(Spacer(1, 0.2*inch))
    
    # Create timetable data
    days = ['MON', 'TUE', 'WED', 'THU', 'FRI']
    time_slots = [
        ('8:30 - 9:55', '08:30'),
        ('9:55 - 11:20', '09:55'),
        ('11:20 - 12:45', '11:20'),
        ('12:45 - 1:40', 'BREAK'),
        ('1:40 - 3:05', '13:40'),
        ('3:05 - 4:30', '15:05')
    ]
    
    # Build table data
    data = [['Time'] + days]
    
    for time_label, time_key in time_slots:
        if time_key == 'BREAK':
            row = [time_label, 'Break / Prayer Time', '', '', '', '']
            data.append(row)
        else:
            row = [time_label]
            for day in days:
                cell_content = ''
                for entry in entries:
                    if entry.day_of_week == day and entry.start_time.strftime('%H:%M') == time_key:
                        cell_content = f"{entry.course.code}\n{entry.course.name}\nSection {entry.section.name}\n{entry.teacher.full_name}"
                        break
                row.append(cell_content)
            data.append(row)
    
    # Create table
    table = Table(data, colWidths=[1.2*inch, 1.8*inch, 1.8*inch, 1.8*inch, 1.8*inch, 1.8*inch])
    
    # Style table
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#004b8d')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (0, -1), colors.HexColor('#f1f5f9')),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#cbd5e1')),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('TOPPADDING', (0, 1), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    
    # Highlight break row
    for i, (_, time_key) in enumerate(time_slots):
        if time_key == 'BREAK':
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, i+1), (-1, i+1), colors.HexColor('#ffb703')),
                ('SPAN', (1, i+1), (-1, i+1)),
            ]))
    
    elements.append(table)
    
    # Footer
    elements.append(Spacer(1, 0.3*inch))
    footer_style = ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, textColor=colors.grey)
    footer_text = f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | SmartTimetable AI"
    footer = Paragraph(footer_text, footer_style)
    elements.append(footer)
    
    # Build PDF
    doc.build(elements)
    return filepath
