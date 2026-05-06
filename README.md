# SmartTimetable AI - University Scheduler

A modern, AI-powered university timetable scheduling system with advanced UI and comprehensive export functionality.

## 🚀 Quick Start

### Option 1: Using the Batch File (Easiest - Windows)

Simply double-click `start.bat` or run:
```bash
start.bat
```

This will automatically:
- Activate the virtual environment (if it exists)
- Install/update all dependencies
- Start the application

### Option 2: Using Python Directly

From the root directory:
```bash
python run.py
```

### Option 3: Manual Setup

```bash
# Navigate to the university_scheduler directory
cd university_scheduler

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

## 📦 Installation

### 1. Install Dependencies

```bash
pip install -r university_scheduler/requirements.txt
```

**Required packages:**
- Flask and extensions (SQLAlchemy, Login, Migrate, WTF)
- ReportLab (PDF generation)
- Pandas (CSV/Excel export)
- OpenPyXL (Excel support)
- PuLP (Optimization)

### 2. Set Up Database

The application uses SQLite by default. The database will be created automatically on first run.

### 3. Access the Application

Open your browser and navigate to:
```
http://localhost:5000
```

## ✨ Features

### Modern UI
- 🎨 Advanced glassmorphism effects
- ✨ Smooth animations and micro-interactions
- 🌈 Gradient overlays and color schemes
- 📱 Responsive design
- 🎭 Dark mode support

### Export Functionality
- 📄 **PDF Export** - Professional formatted timetables
- 📊 **CSV Export** - Spreadsheet-compatible data
- 📈 **Excel Export** - Formatted workbooks with auto-adjusted columns

### Timetable Management
- 🗓️ Section timetables
- 👨‍🏫 Teacher schedules
- 🏢 Room utilization
- 🔍 Advanced search and filtering
- ⚡ AI-powered scheduling

## 📁 Project Structure

```
university_scheduler (1)/
├── run.py                    # Main launcher (NEW)
├── start.bat                 # Windows batch launcher (NEW)
├── README.md                 # This file (NEW)
└── university_scheduler/
    ├── app.py                # Flask application
    ├── config.py             # Configuration
    ├── requirements.txt      # Dependencies
    ├── static/
    │   └── css/
    │       ├── main.css      # Base styles
    │       └── enhanced.css  # Modern enhancements (NEW)
    ├── templates/            # HTML templates
    ├── routes/               # Route handlers
    ├── models/               # Database models
    ├── utils/
    │   ├── pdf_generator.py  # PDF export (NEW)
    │   └── export_utils.py   # CSV/Excel export (NEW)
    └── services/             # Business logic
```

## 🎯 Usage

### Exporting Timetables

1. **Navigate to View Timetables**
   - Go to Schedule → View Timetables

2. **Select View Type**
   - Section View
   - Teacher View
   - Room View

3. **Choose Item**
   - Select from the dropdown

4. **Export**
   - Click **Export PDF** for printable format
   - Click **Export CSV** for data analysis
   - Click **Export Excel** for formatted reports

## 🛠️ Troubleshooting

### "Can't open file app.py"

**Solution:** Use `run.py` or `start.bat` from the root directory instead of trying to run `app.py` directly.

```bash
# ✅ Correct
python run.py

# ❌ Wrong
python app.py
```

### Import Errors

**Solution:** Install all dependencies:
```bash
pip install -r university_scheduler/requirements.txt
```

### Port Already in Use

**Solution:** Change the port in `run.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

## 📝 Default Login

After setting up the database, create an admin user or use the default credentials if configured.

## 🎨 UI Enhancements

### New Features
- Floating animations for stat cards
- Shimmer loading effects
- Gradient shift backgrounds
- Smooth hover transitions
- Toast notifications
- Export button styling

### Color Scheme
- Primary: `#004b8d` (Professional Blue)
- Secondary: `#0066cc` (Bright Blue)
- Accent: `#00a8e8` (Sky Blue)
- Success: `#28a745` (Green)
- Warning: `#ffb703` (Amber)

## 📄 License

This project is for educational purposes.

## 🤝 Support

For issues or questions, please check the walkthrough documentation in the `.gemini` folder.

---

**Made with ❤️ using Flask and modern web technologies**
