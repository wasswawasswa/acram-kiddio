#!/usr/bin/env python3
"""
Kiddios Application Runner
Starts the Kiddios Flask application with proper configuration
"""

import os
import sys
from pathlib import Path

# Add backend directory to Python path
backend_dir = Path(__file__).parent / 'backend'
sys.path.insert(0, str(backend_dir))

def check_environment():
    """Check if environment is properly configured"""
    required_vars = ['SECRET_KEY', 'DATABASE_URL']
    missing_vars = []

    for var in required_vars:
        if not os.environ.get(var):
            missing_vars.append(var)

    if missing_vars:
        print("⚠️  Warning: Missing environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        print("   Please check your .env file or set these variables")
        return False

    return True

def load_env_file():
    """Load environment variables from .env file"""
    env_file = Path(__file__).parent / '.env'

    if env_file.exists():
        print("📄 Loading environment from .env file...")
        try:
            from dotenv import load_dotenv
            load_dotenv(env_file)
            print("✅ Environment loaded successfully")
            return True
        except ImportError:
            print("⚠️  python-dotenv not installed. Install with: pip install python-dotenv")
            return False
    else:
        print("⚠️  .env file not found. Using system environment variables.")
        return False

def main():
    """Main application entry point"""
    print("🚀 Starting Kiddios Application")
    print("=" * 50)

    # Load environment variables
    load_env_file()

    # Check environment configuration
    if not check_environment():
        print("❌ Environment configuration incomplete")
        print("   Please run 'python setup.py' to configure the application")
        sys.exit(1)

    # Import and run the Flask application
    try:
        from app import app, socketio

        # Get configuration
        host = os.environ.get('HOST', '0.0.0.0')
        port = int(os.environ.get('PORT', 5000))
        debug = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'

        print(f"🌐 Starting server on http://{host}:{port}")
        print(f"🔧 Debug mode: {'ON' if debug else 'OFF'}")
        print("=" * 50)

        # Run the application
        socketio.run(app, host=host, port=port, debug=debug)

    except ImportError as e:
        print(f"❌ Failed to import application: {e}")
        print("   Make sure you're running from the project root directory")
        print("   and all dependencies are installed: pip install -r requirements.txt")
        sys.exit(1)

    except Exception as e:
        print(f"❌ Failed to start application: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()