# Kiddios - Safe Social Media for Kids

A comprehensive social media platform designed specifically for children with robust parental controls, content moderation, and age-appropriate features.

## Features

### For Kids
- ✅ **Safe Video Sharing** - Upload and share videos with friends
- ✅ **Real-time Chat** - Message friends with parental monitoring
- ✅ **Discover Content** - Explore videos by category and interests
- ✅ **Like & Comment** - Interact with content safely
- ✅ **User Search** - Find and connect with other kids
- ✅ **Download Content** - Save favorite videos offline

### For Parents
- ✅ **Parental Consent** - Email verification required for account creation
- ✅ **Content Monitoring** - All uploads are moderated
- ✅ **Screen Time Limits** - Configurable daily usage limits
- ✅ **Privacy Controls** - Manage who can contact your child
- ✅ **Activity Reports** - Monitor your child's activity

### Technical Features
- ✅ **Real-time Communication** - WebSocket-based chat system
- ✅ **File Upload System** - Secure video/image upload with validation
- ✅ **User Authentication** - JWT-based secure authentication
- ✅ **Content Moderation** - Automated and manual content review
- ✅ **Search Functionality** - User and content search
- ✅ **Notification System** - Real-time notifications

## Tech Stack

- **Backend**: Python Flask + PostgreSQL
- **Real-time**: Flask-SocketIO
- **Authentication**: JWT (JSON Web Tokens)
- **File Storage**: Local file system (easily upgradeable to cloud storage)
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Database**: PostgreSQL with SQLAlchemy ORM

## 🚀 Quick Start - Multiple Deployment Options

### Prerequisites
- Python 3.8+ (for full backend)
- PostgreSQL database (for full backend)
- Gmail account (for email verification) or other SMTP provider

---

## 🌐 **Deployment Options**

### **Option 1: Full Flask Backend (Recommended)**
*Complete functionality with database, authentication, real-time features*

1. **Setup:**
    ```bash
    git clone <repository-url>
    cd kiddios
    python setup.py
    ```

2. **Configure environment:**
    Edit `.env` file with your settings:
    ```env
    DATABASE_URL=postgresql://localhost/kiddios
    SMTP_USERNAME=your-email@gmail.com
    SMTP_PASSWORD=your-app-password
    GOOGLE_CLIENT_ID=your-google-client-id
    GOOGLE_CLIENT_SECRET=your-google-client-secret
    ```

3. **Create demo data (optional):**
    ```bash
    python demo.py
    ```

4. **Run the application:**
    ```bash
    python run.py
    ```

5. **Open in browser:**
    ```
    http://localhost:5000
    ```

---

### **Option 2: Simple HTTP Server (Static Files Only)**
*Frontend only - no backend features*

```bash
python serve.py
```

**Access:** `http://localhost:8000`

**Features Available:**
- ✅ View the interface
- ✅ Navigate between screens
- ❌ No user accounts
- ❌ No real data
- ❌ No backend features

---

### **Option 3: Glitch Deployment (Cloud)**
*Full application in the cloud*

1. **Go to [Glitch.com](https://glitch.com)**
2. **Create new project** → Import from GitHub
3. **Import:** `https://github.com/your-username/kiddios`
4. **Wait for installation** (may take a few minutes)
5. **Your app will be live at:** `https://your-project-name.glitch.me`

**Glitch Configuration:**
- ✅ Auto-detects Glitch environment
- ✅ Uses Glitch's built-in PostgreSQL
- ✅ Automatic HTTPS
- ✅ No server setup required

---

### **Option 4: Built-in Python HTTP Server**
*Quick static file serving*

```bash
python3 -m http.server 8000
```

**Access:** `http://localhost:8000/kiddios.html`

**Note:** Same limitations as Option 2

---

## 🔧 **Environment Configuration**

### **Local Development (.env)**
```env
# Database
DATABASE_URL=postgresql://localhost/kiddios

# Email (for parental verification)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password

# Google OAuth
GOOGLE_CLIENT_ID=your-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-client-secret

# Flask Settings
SECRET_KEY=your-secret-key-here
FLASK_ENV=development
```

### **Glitch Environment**
Glitch automatically provides:
- ✅ PostgreSQL database
- ✅ Environment variables
- ✅ HTTPS certificates
- ✅ Domain name

**Glitch Environment Variables:**
```env
DATABASE_URL=postgresql://...
PROJECT_DOMAIN=your-project-name
GLITCH=true
```

---

## 🌍 **Domain Information**

| Deployment | Domain | Backend | Features |
|------------|--------|---------|----------|
| **Local Flask** | `http://localhost:5000` | ✅ Full | All features |
| **Simple HTTP** | `http://localhost:8000` | ❌ None | UI only |
| **Glitch** | `https://your-project-name.glitch.me` | ✅ Full | All features |
| **Python HTTP** | `http://localhost:8000/kiddios.html` | ❌ None | UI only |

---

## 🧪 **Testing Your Deployment**

### **Quick Test - Is Everything Working?**

Run this simple test to verify Kiddios is working:
```bash
python simple_test.py
```

This will check:
- ✅ Server is running
- ✅ Frontend loads
- ✅ User registration works
- ✅ Basic functionality

### **Comprehensive Testing**

Run the full authentication test suite:
```bash
python test_auth.py
```

This tests all authentication features:
- ✅ Server health check
- ✅ User registration
- ✅ Account verification
- ✅ User login
- ✅ Session management
- ✅ Protected endpoints
- ✅ Google OAuth simulation

### **Testing Different Deployment Options**

#### **Local Flask Backend Testing:**
```bash
# Start server
python run.py

# Test in another terminal
python simple_test.py
```

#### **Simple HTTP Server Testing:**
```bash
# Start static server
python serve.py

# Test frontend loading
curl http://localhost:8000/kiddios.html
```

#### **Built-in Python HTTP Server Testing:**
```bash
# Start basic server
python3 -m http.server 8000

# Test frontend loading
curl http://localhost:8000/kiddios.html
```

#### **Glitch Deployment Testing:**
1. **Deploy to Glitch**
2. **Open:** `https://your-project-name.glitch.me`
3. **Check logs** in Glitch console
4. **Test all features** work in cloud environment

### **Manual Testing Guide**

#### **For Local Flask Backend (Full Features):**
1. **Start:** `python run.py`
2. **Open:** http://localhost:5000

#### **For Simple HTTP Server (UI Only):**
1. **Start:** `python serve.py`
2. **Open:** http://localhost:8000

#### **For Glitch Deployment:**
1. **Deploy to Glitch**
2. **Open:** `https://your-project-name.glitch.me`

### **Feature Testing Checklist**

#### **Authentication Testing:**
- ✅ **Signup:** Enter details → Check email → Verify code
- ✅ **Login:** Use credentials → Access main app
- ✅ **Google OAuth:** Click button → Authenticate
- ✅ **Profile Pictures:** Upload → Update avatar
- ✅ **Session:** Refresh page → Stay logged in

#### **Social Features Testing:**
- ✅ **Content Creation:** Upload video/image → Add caption
- ✅ **Feed:** View posts → Like → Comment
- ✅ **Search:** Find users → Follow them
- ✅ **Chat:** Send messages → Real-time updates
- ✅ **Notifications:** Check alerts → Mark as read

#### **Parental Controls Testing:**
- ✅ **Age Verification:** 5-12 years only
- ✅ **Email Verification:** Parent consent required
- ✅ **Content Filtering:** Safe content only
- ✅ **Privacy Settings:** Manage visibility

### **Troubleshooting**

#### **Common Issues:**

**❌ "Backend API required" message:**
- **Solution:** Start Flask server with `python run.py`
- **Cause:** Using static server without backend

**❌ "Connection refused" error:**
- **Solution:** Check if server is running on correct port
- **Check:** `netstat -tlnp | grep :5000`

**❌ "Database connection failed":**
- **Solution:** Ensure PostgreSQL is running
- **Check:** `sudo systemctl status postgresql`

**❌ "Email not sending":**
- **Solution:** Configure SMTP settings in `.env`
- **Check:** Gmail app password or alternative SMTP

**❌ Glitch deployment issues:**
- **Solution:** Check Glitch logs for errors
- **Check:** Environment variables are set correctly

### **Performance Testing**

#### **Load Testing:**
```bash
# Install locust for load testing
pip install locust

# Run load test
locust -f locustfile.py
```

#### **API Response Times:**
- **Target:** < 500ms for most endpoints
- **Check:** Browser developer tools → Network tab

#### **File Upload Testing:**
- **Max size:** 100MB per file
- **Supported:** MP4, AVI, MOV, JPG, PNG, GIF
- **Test:** Upload large files → Check progress

### Demo Accounts

After running `python demo.py`, you can login with these accounts:
- **alex_kid** (age 10) - Password: `demo123`
- **sarah_artist** (age 9) - Password: `demo123`
- **mike_gamer** (age 11) - Password: `demo123`
- **lily_dancer** (age 8) - Password: `demo123`

### Quick Test - Is Everything Working?

Run this simple test to verify Kiddios is working:
```bash
python simple_test.py
```

This will check:
- ✅ Server is running
- ✅ Frontend loads
- ✅ User registration works
- ✅ Basic functionality

### Comprehensive Testing

Run the full authentication test suite:
```bash
python test_auth.py
```

This tests all authentication features:
- ✅ Server health check
- ✅ User registration
- ✅ Account verification
- ✅ User login
- ✅ Session management
- ✅ Protected endpoints
- ✅ Google OAuth simulation

### Manual Testing Guide

1. **Start the Application**:
   ```bash
   python run.py
   ```

2. **Open in Browser**: http://localhost:5000

3. **Test User Registration**:
   - Click "Sign Up"
   - Fill form: username, password, age (5-12), parent email
   - Check console/terminal for verification code
   - Enter 6-digit code to verify account

4. **Test Login**:
   - Use registered credentials
   - Should redirect to main app

5. **Test Google OAuth**:
   - Click "Sign in with Google"
   - Should work with demo implementation

6. **Test Profile Pictures**:
   - Go to Profile → Edit Profile
   - Click "Change Photo"
   - Upload PNG/JPG/GIF file (max 5MB)
   - Avatar should update immediately

7. **Test Content Creation**:
   - Click "Create" tab
   - Upload video or image
   - Add caption and tags
   - Should appear in feed

8. **Test Social Features**:
   - Search for users with demo accounts
   - Like and comment on videos
   - Send messages to other users
   - Check notifications

### Test Accounts
- **Admin Account**: username: `admin`, password: `admin123`
- **Demo User**: Create new account with parental email verification

## 🔐 Authentication System

### Account Creation Process
1. Child enters username, password, age (5-12), and parent's email
2. System validates input and sends 6-digit verification code to parent
3. Parent receives professional email with verification code
4. Child enters code to activate account
5. Account is created and ready to use

### Login Methods
- **Traditional Login**: Username and password with session management
- **Google OAuth**: Sign in with Google account (auto-verified)
- **Session Security**: Automatic logout on authentication errors

### Security Features
- JWT token-based API authentication
- Session management with automatic expiration
- Rate limiting to prevent abuse
- Input validation and sanitization
- File upload security with type/size validation
- CSRF protection

## 📧 Email Configuration

### Gmail Setup (Recommended)
1. Enable 2-factor authentication on Gmail
2. Generate App Password:
   - Go to Google Account → Security → 2-Step Verification → App passwords
   - Generate password for "Kiddios"
3. Update `.env`:
   ```env
   SMTP_USERNAME=your-gmail@gmail.com
   SMTP_PASSWORD=your-16-character-app-password
   ```

### Other SMTP Providers
```env
SMTP_SERVER=your-smtp-server.com
SMTP_PORT=587
SMTP_USERNAME=your-username
SMTP_PASSWORD=your-password
```

## 🔑 Google OAuth Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create/select project → APIs & Services → Credentials
3. Create OAuth 2.0 Client ID
4. Add authorized redirect URI: `http://localhost:5000/api/auth/google/callback`
5. Update `.env`:
   ```env
   GOOGLE_CLIENT_ID=your-client-id.apps.googleusercontent.com
   GOOGLE_CLIENT_SECRET=your-client-secret
   ```

## 🗄️ Database Setup

### Local PostgreSQL
```bash
# Install PostgreSQL (Ubuntu/Debian)
sudo apt-get install postgresql postgresql-contrib

# Create database
sudo -u postgres createdb kiddios

# Optional: Create dedicated user
sudo -u postgres createuser --interactive --pwprompt kiddios_user
```

### Connection String
```env
DATABASE_URL=postgresql://username:password@localhost/kiddios
```

## API Documentation

### Authentication Endpoints
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `POST /api/auth/verify` - Verify parental consent
- `POST /api/auth/forgot-password` - Password reset

### Content Endpoints
- `GET /api/videos` - Get video feed
- `POST /api/videos` - Upload video
- `GET /api/videos/{id}` - Get specific video
- `POST /api/videos/{id}/like` - Like/unlike video
- `GET /api/videos/{id}/comments` - Get video comments
- `POST /api/videos/{id}/comments` - Add comment

### Social Features
- `GET /api/search/users` - Search users
- `GET /api/search/videos` - Search videos
- `POST /api/users/{id}/follow` - Follow/unfollow user
- `GET /api/messages/{id}` - Get messages
- `POST /api/messages/{id}` - Send message

### Parental Controls
- `GET /api/parental-controls` - Get parental settings
- `PUT /api/parental-controls` - Update parental settings

## Project Structure

```
kiddios/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── models.py           # Database models
│   ├── auth.py             # Authentication routes
│   └── api.py              # Main API routes
├── frontend/
│   ├── static/             # CSS, JS, images
│   └── templates/          # HTML templates
├── uploads/                # User uploaded files
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables
└── README.md              # This file
```

## Security Features

- **Input Validation** - All inputs are validated and sanitized
- **Rate Limiting** - API rate limiting to prevent abuse
- **Content Moderation** - Automated content filtering
- **Parental Verification** - Email-based parental consent
- **Secure Authentication** - JWT tokens with expiration
- **File Upload Security** - File type and size validation

## Development

### Running Tests
```bash
python -m pytest
```

### Database Migrations
```bash
# Create migration
flask db migrate -m "migration message"

# Apply migration
flask db upgrade
```

### Code Formatting
```bash
black backend/
```

## Deployment

### Production Setup
1. Set `FLASK_ENV=production` in environment
2. Configure production database
3. Set up email service for parental verification
4. Configure file storage (AWS S3, etc.)
5. Set up reverse proxy (nginx)
6. Enable SSL/HTTPS

### Docker Deployment
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5000

CMD ["python", "backend/app.py"]
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support, email support@kiddios.com or join our Discord community.

## Roadmap

- [ ] Mobile app (React Native)
- [ ] Advanced content moderation with AI
- [ ] Video streaming optimization
- [ ] Multi-language support
- [ ] Advanced analytics for parents
- [ ] Integration with educational platforms

---

**Made with ❤️ for kids, by developers who care about online safety**