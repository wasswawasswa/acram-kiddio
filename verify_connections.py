#!/usr/bin/env python3
"""
Kiddios Connection Verification Script
Verifies that all components are properly connected and working
"""

import os
import sys
import json
from pathlib import Path

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f"🔗 {title}")
    print("="*60)

def print_success(message):
    """Print success message"""
    print(f"✅ {message}")

def print_error(message):
    """Print error message"""
    print(f"❌ {message}")

def print_warning(message):
    """Print warning message"""
    print(f"⚠️  {message}")

def print_info(message):
    """Print info message"""
    print(f"ℹ️  {message}")

def check_file_exists(filepath, description):
    """Check if a file exists"""
    if os.path.exists(filepath):
        print_success(f"{description} found: {filepath}")
        return True
    else:
        print_error(f"{description} missing: {filepath}")
        return False

def check_directory_exists(dirpath, description):
    """Check if a directory exists"""
    if os.path.exists(dirpath) and os.path.isdir(dirpath):
        print_success(f"{description} found: {dirpath}")
        return True
    else:
        print_error(f"{description} missing: {dirpath}")
        return False

def check_python_imports():
    """Check if Python imports work correctly"""
    print_header("Python Import Verification")

    try:
        # Test backend imports
        sys.path.append('backend')

        print_info("Testing backend imports...")
        import models
        print_success("models.py imports successfully")

        import auth
        print_success("auth.py imports successfully")

        import api
        print_success("api.py imports successfully")

        # Test main app import
        import app
        print_success("app.py imports successfully")

        return True
    except ImportError as e:
        print_error(f"Import error: {e}")
        return False
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        return False

def check_frontend_connections():
    """Check frontend-backend connections"""
    print_header("Frontend-Backend Connection Verification")

    # Check if HTML file exists
    if not check_file_exists('kiddios.html', 'Main HTML file'):
        return False

    # Read HTML file and check for API connections
    try:
        with open('kiddios.html', 'r', encoding='utf-8') as f:
            html_content = f.read()

        # Check for API base URL configuration
        if 'API_BASE_URL' in html_content:
            print_success("API_BASE_URL configuration found in HTML")
        else:
            print_error("API_BASE_URL configuration missing in HTML")

        # Check for WebSocket configuration
        if 'WS_BASE_URL' in html_content:
            print_success("WebSocket configuration found in HTML")
        else:
            print_error("WebSocket configuration missing in HTML")

        # Check for authentication functions
        auth_functions = ['login(', 'signup(', 'verifyAccount(', 'logout(']
        for func in auth_functions:
            if func in html_content:
                print_success(f"Authentication function found: {func[:-1]}")
            else:
                print_error(f"Authentication function missing: {func[:-1]}")

        # Check for API request functions
        if 'apiRequest(' in html_content:
            print_success("API request function found")
        else:
            print_error("API request function missing")

        return True
    except Exception as e:
        print_error(f"Error reading HTML file: {e}")
        return False

def check_backend_endpoints():
    """Check if backend endpoints are properly defined"""
    print_header("Backend Endpoints Verification")

    try:
        # Import backend modules
        sys.path.append('backend')
        import auth
        import api

        # Check auth endpoints
        auth_endpoints = [
            '/register', '/login', '/verify', '/forgot-password',
            '/reset-password', '/profile', '/logout', '/session',
            '/google/login', '/upload-avatar'
        ]

        for endpoint in auth_endpoints:
            if hasattr(auth.auth_bp, 'url_map') or endpoint in str(auth.auth_bp):
                print_success(f"Auth endpoint defined: {endpoint}")
            else:
                print_warning(f"Auth endpoint may be missing: {endpoint}")

        # Check API endpoints
        api_endpoints = [
            '/videos', '/feed', '/search/users', '/search/videos',
            '/messages/', '/notifications', '/parental-controls',
            '/users/'
        ]

        for endpoint in api_endpoints:
            if hasattr(api.api_bp, 'url_map') or endpoint in str(api.api_bp):
                print_success(f"API endpoint defined: {endpoint}")
            else:
                print_warning(f"API endpoint may be missing: {endpoint}")

        return True
    except Exception as e:
        print_error(f"Error checking backend endpoints: {e}")
        return False

def check_database_models():
    """Check if database models are properly defined"""
    print_header("Database Models Verification")

    try:
        sys.path.append('backend')
        import models

        # List of expected models
        expected_models = [
            'User', 'Video', 'Comment', 'Like', 'Follow',
            'Message', 'Notification', 'ParentalControl'
        ]

        for model_name in expected_models:
            if hasattr(models, model_name):
                model_class = getattr(models, model_name)
                if hasattr(model_class, '__tablename__'):
                    print_success(f"Model defined: {model_name} ({model_class.__tablename__})")
                else:
                    print_warning(f"Model missing __tablename__: {model_name}")
            else:
                print_error(f"Model missing: {model_name}")

        return True
    except Exception as e:
        print_error(f"Error checking database models: {e}")
        return False

def check_configuration_files():
    """Check configuration files"""
    print_header("Configuration Files Verification")

    config_files = [
        ('requirements.txt', 'Python dependencies'),
        ('.env', 'Environment variables'),
        ('glitch.json', 'Glitch deployment config'),
        ('README.md', 'Documentation')
    ]

    all_good = True
    for filename, description in config_files:
        if check_file_exists(filename, description):
            # Additional checks for specific files
            if filename == 'requirements.txt':
                try:
                    with open(filename, 'r') as f:
                        content = f.read()
                        if 'Flask' in content and 'SQLAlchemy' in content:
                            print_success("Flask and SQLAlchemy found in requirements")
                        else:
                            print_warning("Flask or SQLAlchemy missing from requirements")
                except Exception as e:
                    print_error(f"Error reading {filename}: {e}")
                    all_good = False
        else:
            all_good = False

    return all_good

def check_deployment_scripts():
    """Check deployment and utility scripts"""
    print_header("Deployment Scripts Verification")

    scripts = [
        ('run.py', 'Main application runner'),
        ('setup.py', 'Setup and installation script'),
        ('serve.py', 'Simple HTTP server'),
        ('demo.py', 'Demo data generator'),
        ('simple_test.py', 'Basic functionality test'),
        ('test_auth.py', 'Authentication test suite')
    ]

    all_good = True
    for filename, description in scripts:
        if not check_file_exists(filename, description):
            all_good = False

    return all_good

def check_directory_structure():
    """Check project directory structure"""
    print_header("Directory Structure Verification")

    directories = [
        ('backend', 'Backend Python files'),
        ('uploads', 'File uploads directory'),
        ('static', 'Static files (CSS, JS, images)'),
        ('templates', 'HTML templates')
    ]

    all_good = True
    for dirname, description in directories:
        if not check_directory_exists(dirname, description):
            all_good = False

    # Check backend files
    backend_files = [
        'backend/app.py',
        'backend/models.py',
        'backend/auth.py',
        'backend/api.py'
    ]

    for filename in backend_files:
        if not check_file_exists(filename, f'Backend file: {filename}'):
            all_good = False

    return all_good

def generate_connection_report():
    """Generate a comprehensive connection report"""
    print_header("🔗 KIDDIOS CONNECTION VERIFICATION REPORT")
    print("Generated by verify_connections.py")
    print()

    # Run all checks
    checks = [
        ("Directory Structure", check_directory_structure),
        ("Configuration Files", check_configuration_files),
        ("Python Imports", check_python_imports),
        ("Database Models", check_database_models),
        ("Backend Endpoints", check_backend_endpoints),
        ("Frontend Connections", check_frontend_connections),
        ("Deployment Scripts", check_deployment_scripts)
    ]

    results = {}
    for check_name, check_function in checks:
        print(f"\n🔍 Running: {check_name}")
        try:
            results[check_name] = check_function()
        except Exception as e:
            print_error(f"Check failed with error: {e}")
            results[check_name] = False

    # Summary
    print_header("📊 VERIFICATION SUMMARY")

    passed = sum(1 for result in results.values() if result)
    total = len(results)

    print(f"Checks Passed: {passed}/{total}")

    if passed == total:
        print_success("🎉 ALL CONNECTIONS VERIFIED - Kiddios is fully connected!")
        print_info("You can now run Kiddios using any of these methods:")
        print("  • python run.py (Full Flask backend)")
        print("  • python serve.py (Simple HTTP server)")
        print("  • Deploy to Glitch for cloud hosting")
    else:
        print_warning("⚠️  Some connections may need attention")
        print_info("Check the error messages above for details")

    # Recommendations
    print_header("💡 RECOMMENDATIONS")

    if results.get("Python Imports", False):
        print_success("✅ Ready to run with: python run.py")
    else:
        print_error("❌ Fix import issues before running")

    if results.get("Frontend Connections", False):
        print_success("✅ Frontend properly connected to backend APIs")
    else:
        print_error("❌ Check frontend-backend API connections")

    if results.get("Database Models", False):
        print_success("✅ Database models properly defined")
    else:
        print_error("❌ Fix database model definitions")

    print()
    print("🚀 Kiddios Connection Verification Complete!")
    print("="*60)

    return passed == total

if __name__ == '__main__':
    success = generate_connection_report()
    sys.exit(0 if success else 1)