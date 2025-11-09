from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import os
from datetime import datetime

app = Flask(__name__)

# Configure CORS - Update this with your frontend URL after deployment
CORS(app, resources={
    r"/api/*": {
        "origins": ["*"],  # Change to your Cloudflare Pages URL in production
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": ["Content-Type"]
    }
})

# CSV file path
CSV_FILE = 'submissions.csv'

# Initialize CSV file if it doesn't exist
def init_csv():
    if not os.path.exists(CSV_FILE):
        df = pd.DataFrame(columns=['id', 'name', 'email', 'age', 'timestamp'])
        df.to_csv(CSV_FILE, index=False)
        print(f"Created new CSV file: {CSV_FILE}")

# Validate email format
def is_valid_email(email):
    return '@' in email and '.' in email.split('@')[-1]

@app.route('/')
def home():
    return jsonify({
        "status": "success",
        "message": "Form Submission API is running",
        "endpoints": {
            "submit": "/api/submit (POST)",
            "submissions": "/api/submissions (GET)",
            "health": "/api/health (GET)"
        }
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "success",
        "message": "API is healthy",
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/submit', methods=['POST', 'OPTIONS'])
def submit_form():
    """Handle form submissions"""
    
    # Handle preflight CORS request
    if request.method == 'OPTIONS':
        return '', 204
    
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Validate required fields
        if not data:
            return jsonify({
                "status": "error",
                "message": "No data provided"
            }), 400
        
        required_fields = ['name', 'email', 'age']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({
                    "status": "error",
                    "message": f"Missing required field: {field}"
                }), 400
        
        # Extract and validate data
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        age = data.get('age')
        
        # Validation
        if len(name) < 2:
            return jsonify({
                "status": "error",
                "message": "Name must be at least 2 characters long"
            }), 400
        
        if not is_valid_email(email):
            return jsonify({
                "status": "error",
                "message": "Invalid email format"
            }), 400
        
        try:
            age = int(age)
            if age < 1 or age > 150:
                return jsonify({
                    "status": "error",
                    "message": "Age must be between 1 and 150"
                }), 400
        except (ValueError, TypeError):
            return jsonify({
                "status": "error",
                "message": "Age must be a valid number"
            }), 400
        
        # Read existing data
        try:
            df = pd.read_csv(CSV_FILE)
        except (FileNotFoundError, pd.errors.EmptyDataError):
            init_csv()
            df = pd.read_csv(CSV_FILE)
        
        # Generate new ID
        new_id = 1 if df.empty else int(df['id'].max()) + 1
        
        # Create new entry
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        new_entry = pd.DataFrame([{
            'id': new_id,
            'name': name,
            'email': email,
            'age': age,
            'timestamp': timestamp
        }])
        
        # Append to CSV
        df = pd.concat([df, new_entry], ignore_index=True)
        df.to_csv(CSV_FILE, index=False)
        
        # Return success response
        return jsonify({
            "status": "success",
            "message": "Form submitted successfully",
            "data": {
                "id": new_id,
                "name": name,
                "email": email,
                "age": age,
                "timestamp": timestamp
            }
        }), 201
    
    except Exception as e:
        print(f"Error processing submission: {str(e)}")
        return jsonify({
            "status": "error",
            "message": f"Server error: {str(e)}"
        }), 500

@app.route('/api/submissions', methods=['GET'])
def get_submissions():
    """Get all submissions"""
    try:
        # Check if file exists
        if not os.path.exists(CSV_FILE):
            init_csv()
            return jsonify({
                "status": "success",
                "count": 0,
                "data": []
            })
        
        # Read CSV
        df = pd.read_csv(CSV_FILE)
        
        # Convert to list of dictionaries
        submissions = df.to_dict('records')
        
        return jsonify({
            "status": "success",
            "count": len(submissions),
            "data": submissions
        })
    
    except Exception as e:
        print(f"Error fetching submissions: {str(e)}")
        return jsonify({
            "status": "error",
            "message": f"Error fetching submissions: {str(e)}"
        }), 500

@app.route('/api/submissions/<int:submission_id>', methods=['GET'])
def get_submission(submission_id):
    """Get a specific submission by ID"""
    try:
        if not os.path.exists(CSV_FILE):
            return jsonify({
                "status": "error",
                "message": "No submissions found"
            }), 404
        
        df = pd.read_csv(CSV_FILE)
        submission = df[df['id'] == submission_id]
        
        if submission.empty:
            return jsonify({
                "status": "error",
                "message": f"Submission with ID {submission_id} not found"
            }), 404
        
        return jsonify({
            "status": "success",
            "data": submission.to_dict('records')[0]
        })
    
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Error fetching submission: {str(e)}"
        }), 500

# Initialize CSV on startup
init_csv()

if __name__ == '__main__':
    # For local development
    app.run(debug=True, host='0.0.0.0', port=5000)
