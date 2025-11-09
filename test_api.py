"""
Test script for Form Submission API

Run this script to test all backend endpoints locally.
Usage: python test_api.py
"""

import requests
import json
from datetime import datetime

# Configuration
BASE_URL = "http://localhost:5000"
API_URL = f"{BASE_URL}/api"

# Colors for terminal output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_test(test_name):
    """Print test name"""
    print(f"\n{Colors.BLUE}{Colors.BOLD}Testing: {test_name}{Colors.END}")
    print("-" * 50)

def print_success(message):
    """Print success message"""
    print(f"{Colors.GREEN}✓ {message}{Colors.END}")

def print_error(message):
    """Print error message"""
    print(f"{Colors.RED}✗ {message}{Colors.END}")

def print_info(message):
    """Print info message"""
    print(f"{Colors.YELLOW}ℹ {message}{Colors.END}")

def test_home_endpoint():
    """Test home endpoint"""
    print_test("Home Endpoint (GET /)")
    
    try:
        response = requests.get(BASE_URL)
        
        if response.status_code == 200:
            print_success(f"Status Code: {response.status_code}")
            data = response.json()
            print_success(f"Response: {json.dumps(data, indent=2)}")
            return True
        else:
            print_error(f"Expected 200, got {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Request failed: {str(e)}")
        return False

def test_health_check():
    """Test health check endpoint"""
    print_test("Health Check (GET /api/health)")
    
    try:
        response = requests.get(f"{API_URL}/health")
        
        if response.status_code == 200:
            print_success(f"Status Code: {response.status_code}")
            data = response.json()
            
            if data.get('status') == 'success':
                print_success(f"Health Status: {data.get('status')}")
                print_success(f"Message: {data.get('message')}")
                print_success(f"Timestamp: {data.get('timestamp')}")
                return True
            else:
                print_error("Health check returned non-success status")
                return False
        else:
            print_error(f"Expected 200, got {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Request failed: {str(e)}")
        return False

def test_valid_submission():
    """Test valid form submission"""
    print_test("Valid Form Submission (POST /api/submit)")
    
    test_data = {
        "name": "John Doe",
        "email": "john@example.com",
        "age": 25
    }
    
    print_info(f"Sending: {json.dumps(test_data, indent=2)}")
    
    try:
        response = requests.post(
            f"{API_URL}/submit",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 201:
            print_success(f"Status Code: {response.status_code}")
            data = response.json()
            
            if data.get('status') == 'success':
                print_success(f"Status: {data.get('status')}")
                print_success(f"Message: {data.get('message')}")
                print_success(f"Submission Data: {json.dumps(data.get('data'), indent=2)}")
                return True
            else:
                print_error("Submission returned non-success status")
                return False
        else:
            print_error(f"Expected 201, got {response.status_code}")
            print_error(f"Response: {response.json()}")
            return False
    except Exception as e:
        print_error(f"Request failed: {str(e)}")
        return False

def test_invalid_email():
    """Test submission with invalid email"""
    print_test("Invalid Email (POST /api/submit)")
    
    test_data = {
        "name": "Jane Smith",
        "email": "notanemail",
        "age": 30
    }
    
    print_info(f"Sending: {json.dumps(test_data, indent=2)}")
    
    try:
        response = requests.post(
            f"{API_URL}/submit",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 400:
            print_success(f"Status Code: {response.status_code} (Expected)")
            data = response.json()
            print_success(f"Error Message: {data.get('message')}")
            return True
        else:
            print_error(f"Expected 400, got {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Request failed: {str(e)}")
        return False

def test_invalid_age():
    """Test submission with invalid age"""
    print_test("Invalid Age (POST /api/submit)")
    
    test_data = {
        "name": "Bob Johnson",
        "email": "bob@example.com",
        "age": 200
    }
    
    print_info(f"Sending: {json.dumps(test_data, indent=2)}")
    
    try:
        response = requests.post(
            f"{API_URL}/submit",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 400:
            print_success(f"Status Code: {response.status_code} (Expected)")
            data = response.json()
            print_success(f"Error Message: {data.get('message')}")
            return True
        else:
            print_error(f"Expected 400, got {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Request failed: {str(e)}")
        return False

def test_missing_field():
    """Test submission with missing field"""
    print_test("Missing Field (POST /api/submit)")
    
    test_data = {
        "name": "Alice Brown",
        "age": 28
        # email is missing
    }
    
    print_info(f"Sending: {json.dumps(test_data, indent=2)}")
    
    try:
        response = requests.post(
            f"{API_URL}/submit",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 400:
            print_success(f"Status Code: {response.status_code} (Expected)")
            data = response.json()
            print_success(f"Error Message: {data.get('message')}")
            return True
        else:
            print_error(f"Expected 400, got {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Request failed: {str(e)}")
        return False

def test_get_submissions():
    """Test getting all submissions"""
    print_test("Get All Submissions (GET /api/submissions)")
    
    try:
        response = requests.get(f"{API_URL}/submissions")
        
        if response.status_code == 200:
            print_success(f"Status Code: {response.status_code}")
            data = response.json()
            
            if data.get('status') == 'success':
                count = data.get('count', 0)
                print_success(f"Status: {data.get('status')}")
                print_success(f"Total Submissions: {count}")
                
                if count > 0:
                    print_info("Sample submissions:")
                    for submission in data.get('data', [])[:3]:  # Show first 3
                        print(f"  - ID: {submission.get('id')}, "
                              f"Name: {submission.get('name')}, "
                              f"Email: {submission.get('email')}, "
                              f"Age: {submission.get('age')}")
                return True
            else:
                print_error("Get submissions returned non-success status")
                return False
        else:
            print_error(f"Expected 200, got {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Request failed: {str(e)}")
        return False

def test_get_single_submission():
    """Test getting a single submission"""
    print_test("Get Single Submission (GET /api/submissions/1)")
    
    try:
        response = requests.get(f"{API_URL}/submissions/1")
        
        if response.status_code == 200:
            print_success(f"Status Code: {response.status_code}")
            data = response.json()
            
            if data.get('status') == 'success':
                print_success(f"Status: {data.get('status')}")
                submission = data.get('data', {})
                print_success(f"Submission: {json.dumps(submission, indent=2)}")
                return True
            else:
                print_error("Get submission returned non-success status")
                return False
        elif response.status_code == 404:
            print_info("No submission with ID 1 found (this is okay if CSV is empty)")
            return True
        else:
            print_error(f"Unexpected status code: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Request failed: {str(e)}")
        return False

def run_all_tests():
    """Run all tests"""
    print(f"\n{Colors.BOLD}{'='*50}")
    print(f"Form Submission API Test Suite")
    print(f"{'='*50}{Colors.END}")
    print(f"Base URL: {BASE_URL}")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    tests = [
        ("Home Endpoint", test_home_endpoint),
        ("Health Check", test_health_check),
        ("Valid Submission", test_valid_submission),
        ("Invalid Email", test_invalid_email),
        ("Invalid Age", test_invalid_age),
        ("Missing Field", test_missing_field),
        ("Get All Submissions", test_get_submissions),
        ("Get Single Submission", test_get_single_submission)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print_error(f"Test crashed: {str(e)}")
            results.append((test_name, False))
    
    # Print summary
    print(f"\n{Colors.BOLD}{'='*50}")
    print("Test Summary")
    print(f"{'='*50}{Colors.END}")
    
    passed = sum(1 for _, result in results if result)
    failed = len(results) - passed
    
    for test_name, result in results:
        status = f"{Colors.GREEN}PASSED{Colors.END}" if result else f"{Colors.RED}FAILED{Colors.END}"
        print(f"{test_name}: {status}")
    
    print(f"\n{Colors.BOLD}Total: {len(results)} | "
          f"{Colors.GREEN}Passed: {passed}{Colors.END} | "
          f"{Colors.RED}Failed: {failed}{Colors.END}")
    
    if failed == 0:
        print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 All tests passed!{Colors.END}")
    else:
        print(f"\n{Colors.RED}{Colors.BOLD}⚠ Some tests failed. Check the output above.{Colors.END}")
    
    return failed == 0

if __name__ == "__main__":
    try:
        success = run_all_tests()
        exit(0 if success else 1)
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Tests interrupted by user{Colors.END}")
        exit(1)
    except Exception as e:
        print(f"\n{Colors.RED}Test suite crashed: {str(e)}{Colors.END}")
        exit(1)
