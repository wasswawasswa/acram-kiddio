#!/usr/bin/env python3
"""
Kiddios Setup Script
Sets up the Kiddios application with database, dependencies, and initial configuration
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def run_command(command, description):
    """Run a shell command and handle errors"""
    print(f"🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def install_dependencies():
    """Install Python dependencies"""
    if not os.path.exists('requirements.txt'):
        print("❌ requirements.txt not found")
        return False

    return run_command("pip install -r requirements.txt", "Installing Python dependencies")

def setup_database():
    """Set up PostgreSQL database"""
    print("🗄️  Setting up database...")

    # Check if PostgreSQL is running
    try:
        import psycopg2
        print("✅ PostgreSQL driver available")
    except ImportError:
        print("⚠️  PostgreSQL driver not available. Installing...")
        if not run_command("pip install psycopg2-binary", "Installing PostgreSQL driver"):
            return False

    # Create database if it doesn't exist
    db_url = os.environ.get('DATABASE_URL', 'postgresql://localhost/kiddios')

    if 'localhost' in db_url:
        print("⚠️  Using local PostgreSQL. Make sure PostgreSQL is running.")
        print("   You may need to create the database manually:")
        print("   createdb kiddios")
        print("   Or update DATABASE_URL in .env file")

    return True

def create_env_file():
    """Create .env file if it doesn't exist"""
    if os.path.exists('.env'):
        print("✅ .env file already exists")
        return True

    print("📝 Creating .env file...")

    env_content = """# Flask Configuration
SECRET_KEY=dev-secret-key-change-in-production
JWT_SECRET_KEY=jwt-secret-key-change-in-production

# Database Configuration
DATABASE_URL=postgresql://localhost/kiddios

# Email Configuration (for parental verification)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
FROM_EMAIL=noreply@kiddios.com

# Google OAuth Configuration
GOOGLE_CLIENT_ID=your-google-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-google-client-secret
GOOGLE_REDIRECT_URI=http://localhost:5000/api/auth/google/callback

# Redis Configuration (for caching and sessions)
REDIS_URL=redis://localhost:6379

# File Upload Configuration
MAX_CONTENT_LENGTH=104857600  # 100MB
UPLOAD_FOLDER=uploads

# Security Configuration
SESSION_TIMEOUT=3600  # 1 hour
RATE_LIMIT_REQUESTS=100  # requests per hour
RATE_LIMIT_WINDOW=3600  # 1 hour window

# Flask Environment
FLASK_ENV=development
FLASK_DEBUG=True
"""

    try:
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ .env file created successfully")
        print("⚠️  Please update the configuration values in .env file")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    directories = ['uploads', 'backend', 'static', 'templates']

    for directory in directories:
        Path(directory).mkdir(exist_ok=True)

    print("✅ Directories created")

def setup_admin_user():
    """Set up admin user for testing"""
    print("👤 Setting up admin user...")

    try:
        from backend.app import app, db
        from backend.models import User, ParentalControl

        with app.app_context():
            # Check if admin user exists
            admin = User.query.filter_by(username='admin').first()
            if admin:
                print("✅ Admin user already exists")
                return True

            # Create admin user
            admin = User(
                username='admin',
                email='admin@kiddios.local',
                age=25,
                parent_email='admin@kiddios.local',
                avatar='A',
                is_verified=True
            )
            admin.set_password('admin123')

            parental_control = ParentalControl(user=admin)

            db.session.add(admin)
            db.session.add(parental_control)
            db.session.commit()

            print("✅ Admin user created: admin / admin123")
            return True

    except Exception as e:
        print(f"❌ Failed to create admin user: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 Kiddios Setup")
    print("=" * 50)

    steps = [
        ("Checking Python version", check_python_version),
        ("Creating directories", create_directories),
        ("Creating .env file", create_env_file),
        ("Installing dependencies", install_dependencies),
        ("Setting up database", setup_database),
    ]

    for description, step_func in steps:
        print(f"\n📋 {description}")
        if not step_func():
            print(f"❌ Setup failed at: {description}")
            return False

    # Optional: Set up admin user
    print("\n👤 Optional: Setting up admin user")
    choice = input("Create admin user? (y/N): ").lower().strip()
    if choice == 'y' or choice == 'yes':
        if not setup_admin_user():
            print("⚠️  Admin user setup failed, but setup can continue")

    print("\n" + "=" * 50)
    print("🎉 Kiddios setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Update configuration in .env file")
    print("2. Set up PostgreSQL database if using local")
    print("3. Configure email settings for parental verification")
    print("4. Run the application: python run.py")
    print("5. Open http://localhost:5000 in your browser")
    print("\n📧 For email functionality:")
    print("- Set up Gmail app password or use another SMTP provider")
    print("- Update SMTP_USERNAME and SMTP_PASSWORD in .env")
    print("\n🔑 Default admin login (if created):")
    print("- Username: admin")
    print("- Password: admin123")

    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)