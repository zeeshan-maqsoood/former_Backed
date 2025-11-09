"""
WSGI Configuration for PythonAnywhere Deployment

Instructions:
1. Copy this file to your PythonAnywhere WSGI configuration
2. Update the paths with your username
3. Reload your web app

Location on PythonAnywhere:
/var/www/<username>_pythonanywhere_com_wsgi.py
"""

import sys
import os

# Add your project directory to sys.path
# Replace <username> with your actual PythonAnywhere username
project_home = '/home/<username>/backend'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment variables
os.environ['FLASK_APP'] = 'app.py'

# Import Flask app
from app import app as application

# This is what PythonAnywhere will use to serve your app
