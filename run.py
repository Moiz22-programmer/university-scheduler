"""
Launcher script for University Scheduler
Run this file from the root directory to start the application.
"""
import sys
import os

# Add the university_scheduler directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'university_scheduler'))

# Do not change directory, as it breaks the reloader
# os.chdir(os.path.join(os.path.dirname(__file__), 'university_scheduler'))

# Import and run the app
from app import create_app

if __name__ == '__main__':
    app = create_app()
    print("=" * 60)
    print("🎓 SmartTimetable AI - University Scheduler")
    print("=" * 60)
    print("✅ Server starting...")
    print("🌐 Access the application at: http://localhost:5000")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)
