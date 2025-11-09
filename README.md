# Form Submission Backend API

A Flask-based REST API that handles form submissions and stores data in CSV format using Pandas.

## 🚀 Features

- **Form Submission Endpoint**: POST `/api/submit` to save form data
- **View All Submissions**: GET `/api/submissions` to retrieve all entries
- **View Single Submission**: GET `/api/submissions/:id` to get specific entry
- **Data Storage**: CSV file using Pandas for efficient data management
- **CORS Support**: Enabled for frontend integration
- **Input Validation**: Server-side validation for all fields
- **Health Check**: GET `/api/health` endpoint

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## 🛠️ Local Setup

### 1. Clone the Repository

```bash
git clone <your-backend-repo-url>
cd backend
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

The API will start running on `http://localhost:5000`

## 📡 API Endpoints

### 1. Home / API Info
```
GET /
```

**Response:**
```json
{
  "status": "success",
  "message": "Form Submission API is running",
  "endpoints": {
    "submit": "/api/submit (POST)",
    "submissions": "/api/submissions (GET)",
    "health": "/api/health (GET)"
  }
}
```

### 2. Health Check
```
GET /api/health
```

**Response:**
```json
{
  "status": "success",
  "message": "API is healthy",
  "timestamp": "2025-11-09T11:51:00"
}
```

### 3. Submit Form
```
POST /api/submit
Content-Type: application/json
```

**Request Body:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "age": 25
}
```

**Success Response (201):**
```json
{
  "status": "success",
  "message": "Form submitted successfully",
  "data": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "age": 25,
    "timestamp": "2025-11-09 11:51:00"
  }
}
```

**Error Response (400):**
```json
{
  "status": "error",
  "message": "Invalid email format"
}
```

### 4. Get All Submissions
```
GET /api/submissions
```

**Response:**
```json
{
  "status": "success",
  "count": 2,
  "data": [
    {
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com",
      "age": 25,
      "timestamp": "2025-11-09 11:51:00"
    },
    {
      "id": 2,
      "name": "Jane Smith",
      "email": "jane@example.com",
      "age": 30,
      "timestamp": "2025-11-09 12:00:00"
    }
  ]
}
```

### 5. Get Single Submission
```
GET /api/submissions/<id>
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "age": 25,
    "timestamp": "2025-11-09 11:51:00"
  }
}
```

## 🧪 Testing the API

### Using cURL

**Submit a form:**
```bash
curl -X POST http://localhost:5000/api/submit \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","email":"john@example.com","age":25}'
```

**Get all submissions:**
```bash
curl http://localhost:5000/api/submissions
```

### Using Python

```python
import requests

# Submit form
response = requests.post('http://localhost:5000/api/submit', json={
    'name': 'John Doe',
    'email': 'john@example.com',
    'age': 25
})
print(response.json())

# Get submissions
response = requests.get('http://localhost:5000/api/submissions')
print(response.json())
```

## 🌐 Deployment to PythonAnywhere

### Step 1: Create Account
1. Go to [PythonAnywhere](https://www.pythonanywhere.com/)
2. Sign up for a free account

### Step 2: Upload Code
```bash
# From PythonAnywhere Bash console
git clone <your-backend-repo-url>
cd backend
```

### Step 3: Create Virtual Environment
```bash
mkvirtualenv --python=/usr/bin/python3.10 myenv
workon myenv
pip install -r requirements.txt
```

### Step 4: Configure WSGI File

Create/edit `/var/www/<username>_pythonanywhere_com_wsgi.py`:

```python
import sys
import os

# Add your project directory to the sys.path
project_home = '/home/<username>/backend'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment variables if needed
os.environ['FLASK_APP'] = 'app.py'

# Import your Flask app
from app import app as application
```

### Step 5: Configure Web App
1. Go to **Web** tab
2. Click **Add a new web app**
3. Choose **Manual configuration**
4. Select **Python 3.10**
5. Set source code directory: `/home/<username>/backend`
6. Set working directory: `/home/<username>/backend`
7. Edit WSGI configuration file as shown above
8. Reload the web app

### Step 6: Update CORS Settings

In `app.py`, update CORS origins:
```python
CORS(app, resources={
    r"/api/*": {
        "origins": ["https://your-frontend.pages.dev"],  # Your Cloudflare Pages URL
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": ["Content-Type"]
    }
})
```

### Step 7: Test Deployment
```bash
curl https://<username>.pythonanywhere.com/api/health
```

## 🗂️ Data Storage

Data is stored in `submissions.csv` with the following structure:

| Column    | Type    | Description                    |
|-----------|---------|--------------------------------|
| id        | integer | Auto-incremented unique ID     |
| name      | string  | User's full name               |
| email     | string  | User's email address           |
| age       | integer | User's age                     |
| timestamp | string  | Submission date and time       |

## ✅ Validation Rules

- **Name**: Minimum 2 characters
- **Email**: Must contain @ and valid domain
- **Age**: Must be between 1 and 150

## 🔒 Security Considerations

- Input validation on all fields
- CORS configured for specific origins
- Error messages don't expose sensitive information
- CSV file permissions should be restricted in production

## 📝 Development Notes

### Project Structure
```
backend/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── submissions.csv     # Data storage (auto-generated)
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

### Environment Variables (Optional)

Create `.env` file for configuration:
```
FLASK_ENV=development
FLASK_DEBUG=True
CSV_FILE=submissions.csv
```

## 🐛 Troubleshooting

### CSV File Not Created
- Ensure write permissions in the directory
- Check if app initialization runs: `init_csv()`

### CORS Errors
- Verify frontend URL in CORS configuration
- Check browser console for specific CORS error
- Ensure OPTIONS method is allowed

### ImportError: No module named 'flask'
- Activate virtual environment
- Reinstall dependencies: `pip install -r requirements.txt`

### Port Already in Use
- Change port in `app.py`: `app.run(port=5001)`
- Or kill process using port 5000

## 📦 Dependencies

- **Flask 3.0.0**: Web framework
- **flask-cors 4.0.0**: CORS support
- **pandas 2.1.3**: Data manipulation
- **numpy 1.26.2**: Pandas dependency

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit pull request

## 📄 License

MIT License - feel free to use this project for learning and development.

## 📧 Support

For issues or questions, please open an issue on GitHub.

---

**Live API URL**: `https://<username>.pythonanywhere.com`

**Last Updated**: November 9, 2025
