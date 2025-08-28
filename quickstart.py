#!/usr/bin/env python3
"""
Kiddios Quick Start Script
Sets up and runs the Kiddios application with demo data
"""

import os
import sys
import subprocess
import time
from pathlib import Path

def print_header():
    """Print welcome header"""
    print("🎭 Kiddios - Safe Social Media for Kids")
    print("=" * 50)
    print("🚀 Quick Start Setup")
    print()

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        sys.exit(1)
    print(f"✅ Python {sys.version.split()[0]} detected")

def install_dependencies():
    """Install Python dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def setup_database():
    """Set up the database"""
    print("\n🗄️ Setting up database...")
    try:
        # Import here to avoid import errors before dependencies are installed
        from backend.app import app, db

        with app.app_context():
            db.create_all()
            print("✅ Database tables created successfully")
            return True
    except Exception as e:
        print(f"❌ Database setup failed: {e}")
        return False

def create_demo_data():
    """Create demo data"""
    print("\n🎭 Creating demo data...")
    try:
        subprocess.check_call([sys.executable, 'demo.py'])
        print("✅ Demo data created successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Demo data creation failed: {e}")
        return False

def run_tests():
    """Run authentication tests"""
    print("\n🧪 Running authentication tests...")
    try:
        # Start server in background for testing
        server_process = subprocess.Popen([
            sys.executable, 'run.py'
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)

        # Wait for server to start
        time.sleep(3)

        # Run tests
        result = subprocess.run([
            sys.executable, 'test_auth.py'
        ], capture_output=True, text=True, timeout=30)

        # Stop server
        server_process.terminate()
        server_process.wait()

        if result.returncode == 0:
            print("✅ All authentication tests passed!")
            return True
        else:
            print("⚠️ Some tests failed, but basic functionality should work")
            print("Test output:", result.stdout)
            return True  # Don't fail the whole setup

    except subprocess.TimeoutExpired:
        print("⚠️ Tests timed out, but server should be working")
        return True
    except Exception as e:
        print(f"⚠️ Test execution failed: {e}")
        return True

def start_server():
    """Start the Kiddios server"""
    print("\n🚀 Starting Kiddios server...")
    print("📱 Open http://localhost:5000 in your browser")
    print("🎮 Use these demo accounts to get started:")
    print("   👤 alex_kid (password: demo123)")
    print("   👤 sarah_artist (password: demo123)")
    print("   👤 mike_gamer (password: demo123)")
    print("   👤 lily_dancer (password: demo123)")
    print("\n" + "=" * 50)
    print("🎉 Kiddios is ready! Press Ctrl+C to stop the server.")
    print("=" * 50)

    try:
        subprocess.run([sys.executable, 'run.py'])
    except KeyboardInterrupt:
        print("\n👋 Server stopped. Thanks for using Kiddios!")
    except Exception as e:
        print(f"\n❌ Server error: {e}")

def main():
    """Main setup function"""
    print_header()

    # Step 1: Check Python version
    check_python_version()

    # Step 2: Install dependencies
    if not install_dependencies():
        print("\n❌ Setup failed. Please check the error messages above.")
        sys.exit(1)

    # Step 3: Setup database
    if not setup_database():
        print("\n❌ Database setup failed. Please check your PostgreSQL configuration.")
        sys.exit(1)

    # Step 4: Create demo data
    if not create_demo_data():
        print("\n⚠️ Demo data creation failed, but you can still use the app.")

    # Step 5: Run tests
    run_tests()

    # Step 6: Start server
    start_server()

if __name__ == '__main__':
    main()