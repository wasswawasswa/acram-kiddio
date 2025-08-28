#!/usr/bin/env python3
"""
Simple Kiddios Connection Checker
Checks if all components are properly connected
"""

import os
import sys
from pathlib import Path

def print_header(title):
    print("\n" + "="*50)
    print(f" {title}")
    print("="*50)

def print_success(message):
    print(f"[OK] {message}")

def print_error(message):
    print(f"[ERROR] {message}")

def print_warning(message):
    print(f"[WARNING] {message}")

def check_files():
    """Check if all required files exist"""
    print_header("FILE STRUCTURE CHECK")

    required_files = [
        'kiddios.html',
        'requirements.txt',
        '.env',
        'README.md',
        'backend/app.py',
        'backend/models.py',
        'backend/auth.py',
        'backend/api.py',
        'run.py',
        'setup.py',
        'serve.py'
    ]

    all_good = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print_success(f"Found: {file_path}")
        else:
            print_error(f"Missing: {file_path}")
            all_good = False

    return all_good

def check_imports():
    """Check if Python imports work"""
    print_header("PYTHON IMPORTS CHECK")

    try:
        # Add backend to path
        sys.path.append('backend')

        # Test imports
        import models
        print_success("models.py imports successfully")

        import auth
        print_success("auth.py imports successfully")

        import api
        print_success("api.py imports successfully")

        return True
    except ImportError as e:
        print_error(f"Import error: {e}")
        return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def check_html_connections():
    """Check HTML file connections"""
    print_header("HTML CONNECTIONS CHECK")

    try:
        with open('kiddios.html', 'r', encoding='utf-8') as f:
            content = f.read()

        checks = [
            ('API_BASE_URL', 'API base URL configuration'),
            ('apiRequest(', 'API request function'),
            ('login(', 'Login function'),
            ('signup(', 'Signup function'),
            ('WebSocket', 'WebSocket configuration')
        ]

        all_good = True
        for check, description in checks:
            if check in content:
                print_success(f"Found: {description}")
            else:
                print_error(f"Missing: {description}")
                all_good = False

        return all_good
    except Exception as e:
        print_error(f"Error reading HTML: {e}")
        return False

def check_requirements():
    """Check requirements.txt"""
    print_header("DEPENDENCIES CHECK")

    try:
        with open('requirements.txt', 'r') as f:
            content = f.read()

        required_deps = ['Flask', 'SQLAlchemy', 'JWT']
        all_good = True

        for dep in required_deps:
            if dep in content:
                print_success(f"Found dependency: {dep}")
            else:
                print_error(f"Missing dependency: {dep}")
                all_good = False

        return all_good
    except Exception as e:
        print_error(f"Error reading requirements.txt: {e}")
        return False

def main():
    """Main verification function"""
    print("KIDDIOS CONNECTION VERIFICATION")
    print("Checking if all components are properly connected...")

    checks = [
        ("File Structure", check_files),
        ("Python Imports", check_imports),
        ("HTML Connections", check_html_connections),
        ("Dependencies", check_requirements)
    ]

    results = []
    for check_name, check_func in checks:
        print(f"\nRunning: {check_name}")
        try:
            result = check_func()
            results.append(result)
        except Exception as e:
            print_error(f"Check failed: {e}")
            results.append(False)

    # Summary
    print_header("SUMMARY")

    passed = sum(results)
    total = len(results)

    print(f"Checks passed: {passed}/{total}")

    if passed == total:
        print_success("ALL CONNECTIONS VERIFIED!")
        print("\nYou can now run Kiddios:")
        print("  1. python run.py (Full backend)")
        print("  2. python serve.py (Simple server)")
        print("  3. Deploy to Glitch")
        return True
    else:
        print_error("Some connections need fixing")
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)