#!/usr/bin/env python3
"""
Kiddios Application Tests
Basic tests to verify the application is working correctly
"""

import os
import sys
import requests
from pathlib import Path

# Add backend directory to Python path
backend_dir = Path(__file__).parent / 'backend'
sys.path.insert(0, str(backend_dir))

def test_app_import():
    """Test if the Flask app can be imported"""
    try:
        from app import app
        print("✅ Flask app imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Failed to import Flask app: {e}")
        return False

def test_database_connection():
    """Test database connection"""
    try:
        from app import db
        with db.engine.connect() as connection:
            result = connection.execute("SELECT 1")
            print("✅ Database connection successful")
            return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False

def test_api_endpoints():
    """Test basic API endpoints"""
    base_url = "http://localhost:5000"

    try:
        # Test health endpoint
        response = requests.get(f"{base_url}/api/health", timeout=5)
        if response.status_code == 200:
            print("✅ Health endpoint working")
        else:
            print(f"⚠️  Health endpoint returned status {response.status_code}")
            return False

        # Test auth endpoints (should return 401 without auth)
        auth_endpoints = [
            f"{base_url}/api/auth/profile",
            f"{base_url}/api/videos",
            f"{base_url}/api/notifications"
        ]

        for endpoint in auth_endpoints:
            response = requests.get(endpoint, timeout=5)
            if response.status_code == 401:
                print(f"✅ {endpoint} properly protected")
            else:
                print(f"⚠️  {endpoint} returned status {response.status_code}")
                return False

        return True

    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure the application is running.")
        print("   Start with: python run.py")
        return False
    except Exception as e:
        print(f"❌ API test failed: {e}")
        return False

def test_file_structure():
    """Test if required files and directories exist"""
    required_files = [
        'requirements.txt',
        'backend/app.py',
        'backend/models.py',
        'backend/auth.py',
        'backend/api.py',
        'kiddios.html',
        'run.py'
    ]

    required_dirs = [
        'backend',
        'uploads'
    ]

    missing_files = []
    missing_dirs = []

    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)

    for dir_name in required_dirs:
        if not Path(dir_name).exists():
            missing_dirs.append(dir_name)

    if missing_files:
        print("❌ Missing files:")
        for file in missing_files:
            print(f"   - {file}")
        return False

    if missing_dirs:
        print("❌ Missing directories:")
        for dir_name in missing_dirs:
            print(f"   - {dir_name}")
        return False

    print("✅ All required files and directories present")
    return True

def test_environment():
    """Test environment configuration"""
    required_vars = ['SECRET_KEY', 'DATABASE_URL']
    optional_vars = ['SMTP_USERNAME', 'SMTP_PASSWORD', 'GOOGLE_CLIENT_ID']

    missing_required = []
    missing_optional = []

    for var in required_vars:
        if not os.environ.get(var):
            missing_required.append(var)

    for var in optional_vars:
        if not os.environ.get(var):
            missing_optional.append(var)

    if missing_required:
        print("❌ Missing required environment variables:")
        for var in missing_required:
            print(f"   - {var}")
        return False

    print("✅ Required environment variables present")

    if missing_optional:
        print("⚠️  Missing optional environment variables:")
        for var in missing_optional:
            print(f"   - {var} (needed for email/Google OAuth)")
    else:
        print("✅ Optional environment variables present")

    return True

def main():
    """Run all tests"""
    print("🧪 Kiddios Application Tests")
    print("=" * 50)

    tests = [
        ("File Structure", test_file_structure),
        ("Environment Configuration", test_environment),
        ("Flask App Import", test_app_import),
        ("Database Connection", test_database_connection),
        ("API Endpoints", test_api_endpoints),
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        print(f"\n📋 {test_name}")
        if test_func():
            passed += 1

    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")

    if passed == total:
        print("🎉 All tests passed! Your Kiddios application is ready.")
        print("\n🚀 You can now:")
        print("   - Open http://localhost:5000 in your browser")
        print("   - Create a test account")
        print("   - Start exploring the features")
    else:
        print("❌ Some tests failed. Please check the output above.")
        print("\n🔧 To fix common issues:")
        print("   - Run 'python setup.py' to configure the application")
        print("   - Make sure PostgreSQL is running")
        print("   - Check your .env file configuration")
        print("   - Install dependencies: pip install -r requirements.txt")

    return passed == total

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)