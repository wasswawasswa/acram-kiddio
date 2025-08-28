#!/usr/bin/env python3
"""
Kiddios Domain Setup Script
Sets up custom domain deployment for Kiddios
"""

import os
import json
import subprocess
import sys
from pathlib import Path

def print_header(title):
    print("\n" + "="*60)
    print(f" {title}")
    print("="*60)

def print_success(message):
    print(f"[SUCCESS] {message}")

def print_info(message):
    print(f"[INFO] {message}")

def print_warning(message):
    print(f"[WARNING] {message}")

def setup_vercel_deployment():
    """Setup Vercel deployment with custom domain"""
    print_header("VERCEL DEPLOYMENT SETUP")

    # Create vercel.json
    vercel_config = {
        "version": 2,
        "builds": [
            {
                "src": "run.py",
                "use": "@vercel/python"
            }
        ],
        "routes": [
            {
                "src": "/(.*)",
                "dest": "run.py"
            }
        ],
        "env": {
            "FLASK_ENV": "production",
            "SECRET_KEY": "@secret-key"
        }
    }

    with open('vercel.json', 'w') as f:
        json.dump(vercel_config, f, indent=2)

    print_success("Created vercel.json configuration")
    print_info("To deploy to Vercel:")
    print("  1. Install Vercel CLI: npm i -g vercel")
    print("  2. Run: vercel --prod")
    print("  3. Add custom domain: vercel domains add yourdomain.com")
    print("  4. Your domain: https://yourdomain.com")

def setup_railway_deployment():
    """Setup Railway deployment"""
    print_header("RAILWAY DEPLOYMENT SETUP")

    # Create railway.json
    railway_config = {
        "build": {
            "builder": "NIXPACKS"
        },
        "deploy": {
            "startCommand": "python run.py"
        },
        "env": {
            "FLASK_ENV": "production",
            "SECRET_KEY": "your-secret-key-here"
        }
    }

    with open('railway.json', 'w') as f:
        json.dump(railway_config, f, indent=2)

    print_success("Created railway.json configuration")
    print_info("To deploy to Railway:")
    print("  1. Install Railway CLI: npm install -g @railway/cli")
    print("  2. Login: railway login")
    print("  3. Deploy: railway deploy")
    print("  4. Add domain: railway domain add yourdomain.com")
    print("  5. Your domain: https://yourdomain.com")

def setup_render_deployment():
    """Setup Render deployment"""
    print_header("RENDER DEPLOYMENT SETUP")

    # Create render.yaml
    render_config = {
        "services": [
            {
                "type": "web",
                "name": "kiddios",
                "runtime": "python3",
                "buildCommand": "pip install -r requirements.txt",
                "startCommand": "python run.py",
                "envVars": [
                    {
                        "key": "FLASK_ENV",
                        "value": "production"
                    },
                    {
                        "key": "SECRET_KEY",
                        "generateValue": True
                    }
                ]
            }
        ]
    }

    with open('render.yaml', 'w') as f:
        json.dump(render_config, f, indent=2)

    print_success("Created render.yaml configuration")
    print_info("To deploy to Render:")
    print("  1. Go to render.com and create account")
    print("  2. Connect your GitHub repository")
    print("  3. Use the render.yaml configuration")
    print("  4. Add custom domain in Render dashboard")
    print("  5. Your domain: https://your-app-name.onrender.com")

def setup_digitalocean_app_platform():
    """Setup DigitalOcean App Platform deployment"""
    print_header("DIGITALOCEAN APP PLATFORM SETUP")

    # Create .do/app.yaml
    os.makedirs('.do', exist_ok=True)

    do_config = {
        "name": "kiddios",
        "services": [
            {
                "name": "web",
                "source_dir": "/",
                "github": {
                    "repo": "your-username/kiddios",
                    "branch": "main"
                },
                "run_command": "python run.py",
                "environment_slug": "python",
                "instance_count": 1,
                "instance_size_slug": "basic-xxs",
                "envs": [
                    {
                        "key": "FLASK_ENV",
                        "value": "production"
                    },
                    {
                        "key": "SECRET_KEY",
                        "type": "SECRET",
                        "value": "your-secret-key"
                    }
                ]
            }
        ]
    }

    with open('.do/app.yaml', 'w') as f:
        json.dump(do_config, f, indent=2)

    print_success("Created .do/app.yaml configuration")
    print_info("To deploy to DigitalOcean:")
    print("  1. Go to cloud.digitalocean.com")
    print("  2. Create App Platform app")
    print("  3. Connect your GitHub repository")
    print("  4. Add custom domain in DO dashboard")
    print("  5. Your domain: https://your-app-name.ondigitalocean.app")

def setup_heroku_deployment():
    """Setup Heroku deployment"""
    print_header("HEROKU DEPLOYMENT SETUP")

    # Create Procfile
    with open('Procfile', 'w') as f:
        f.write("web: python run.py\n")

    # Create runtime.txt
    with open('runtime.txt', 'w') as f:
        f.write("python-3.9.7\n")

    print_success("Created Procfile and runtime.txt")
    print_info("To deploy to Heroku:")
    print("  1. Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli")
    print("  2. Login: heroku login")
    print("  3. Create app: heroku create your-app-name")
    print("  4. Add PostgreSQL: heroku addons:create heroku-postgresql:hobby-dev")
    print("  5. Deploy: git push heroku main")
    print("  6. Add domain: heroku domains:add www.yourdomain.com")
    print("  7. Your domain: https://your-app-name.herokuapp.com")

def setup_fly_io_deployment():
    """Setup Fly.io deployment"""
    print_header("FLY.IO DEPLOYMENT SETUP")

    # Create fly.toml
    fly_config = """app = "kiddios"
kill_signal = "SIGINT"
kill_timeout = 5
processes = []

[env]
  FLASK_ENV = "production"

[experimental]
  allowed_public_ports = []
  auto_rollback = true

[[services]]
  http_checks = []
  internal_port = 5000
  processes = ["app"]
  protocol = "tcp"
  script_checks = []

  [services.concurrency]
    hard_limit = 25
    soft_limit = 20
    type = "connections"

  [[services.ports]]
    force_https = true
    handlers = ["http"]
    port = 80

  [[services.ports]]
    handlers = ["tls", "http"]
    port = 443

  [[services.tcp_checks]]
    grace_period = "1s"
    interval = "15s"
    restart_limit = 0
    timeout = "2s"
"""

    with open('fly.toml', 'w') as f:
        f.write(fly_config)

    print_success("Created fly.toml configuration")
    print_info("To deploy to Fly.io:")
    print("  1. Install Fly CLI: curl -L https://fly.io/install.sh | sh")
    print("  2. Login: fly auth login")
    print("  3. Launch: fly launch")
    print("  4. Deploy: fly deploy")
    print("  5. Add domain: fly certs add yourdomain.com")
    print("  6. Your domain: https://your-app-name.fly.dev")

def create_domain_config():
    """Create domain configuration guide"""
    print_header("CUSTOM DOMAIN CONFIGURATION")

    config_guide = """
# Custom Domain Setup Guide for Kiddios

## 1. Choose Your Domain Provider
- Namecheap.com
- GoDaddy.com
- Google Domains
- Cloudflare Registrar

## 2. Point Domain to Your Hosting

### For Vercel:
1. Add domain in Vercel dashboard
2. Update nameservers or add CNAME record
3. Wait for SSL certificate (automatic)

### For Railway:
1. Add domain in Railway dashboard
2. Update DNS records as instructed
3. SSL certificate is automatic

### For Render:
1. Add custom domain in Render dashboard
2. Update DNS records (usually CNAME)
3. SSL certificate is automatic

### For DigitalOcean:
1. Add domain in DO App Platform
2. Update DNS records
3. SSL certificate is automatic

### For Heroku:
1. Add custom domain: heroku domains:add yourdomain.com
2. Update DNS records to point to Heroku
3. SSL certificate via Heroku SSL add-on

### For Fly.io:
1. Add certificate: fly certs add yourdomain.com
2. Update DNS records to point to Fly.io
3. SSL certificate is automatic

## 3. DNS Configuration Examples

### CNAME Record (for subdomains):
```
Type: CNAME
Name: www
Value: your-app-name.vercel.app
```

### A Records (for root domain):
```
Type: A
Name: @
Value: [Get IP from your hosting provider]
```

## 4. Test Your Domain
- Visit https://yourdomain.com
- Test all Kiddios features
- Check SSL certificate (should show secure lock)
- Test mobile responsiveness

## 5. Domain Management Tips
- Use Cloudflare for DNS management (free)
- Enable SSL/TLS encryption
- Set up domain redirects (www → non-www or vice versa)
- Configure email if needed
- Set up domain monitoring
"""

    with open('DOMAIN_SETUP.md', 'w') as f:
        f.write(config_guide)

    print_success("Created DOMAIN_SETUP.md with comprehensive guide")

def create_production_env():
    """Create production environment configuration"""
    print_header("PRODUCTION ENVIRONMENT SETUP")

    prod_env = """# Production Environment Variables for Kiddios

# Flask Configuration
FLASK_ENV=production
SECRET_KEY=your-super-secret-key-change-this-in-production

# Database (PostgreSQL)
DATABASE_URL=postgresql://username:password@hostname:5432/database_name

# Email Configuration (Gmail recommended)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-specific-password

# Google OAuth (Production)
GOOGLE_CLIENT_ID=your-production-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-production-client-secret

# File Upload Configuration
MAX_CONTENT_LENGTH=104857600
UPLOAD_FOLDER=/app/uploads

# Security
SESSION_COOKIE_SECURE=True
SESSION_COOKIE_HTTPONLY=True
SESSION_COOKIE_SAMESITE=Lax

# Redis (for sessions and caching - optional)
REDIS_URL=redis://localhost:6379

# Logging
LOG_LEVEL=INFO
LOG_FILE=/app/logs/kiddios.log

# Admin Configuration
ADMIN_EMAIL=admin@yourdomain.com
SUPPORT_EMAIL=support@yourdomain.com

# Analytics (optional)
GOOGLE_ANALYTICS_ID=GA_MEASUREMENT_ID

# CDN Configuration (optional)
CDN_URL=https://cdn.yourdomain.com
STATIC_URL=https://static.yourdomain.com
"""

    with open('.env.production', 'w') as f:
        f.write(prod_env)

    print_success("Created .env.production template")

def main():
    """Main domain setup function"""
    print("KIDDIOS CUSTOM DOMAIN SETUP")
    print("="*60)
    print("Setting up deployment configurations for custom domains...")

    # Create all deployment configurations
    setup_vercel_deployment()
    setup_railway_deployment()
    setup_render_deployment()
    setup_digitalocean_app_platform()
    setup_heroku_deployment()
    setup_fly_io_deployment()

    # Create domain configuration guide
    create_domain_config()
    create_production_env()

    print_header("DEPLOYMENT OPTIONS SUMMARY")

    deployments = [
        ("Vercel", "vercel.com", "vercel --prod", "your-app.vercel.app"),
        ("Railway", "railway.app", "railway deploy", "your-app.up.railway.app"),
        ("Render", "render.com", "git push render main", "your-app.onrender.com"),
        ("DigitalOcean", "digitalocean.com", "doctl apps deploy", "your-app.ondigitalocean.app"),
        ("Heroku", "heroku.com", "git push heroku main", "your-app.herokuapp.com"),
        ("Fly.io", "fly.io", "fly deploy", "your-app.fly.dev")
    ]

    print("Available deployment platforms:")
    for name, url, command, domain in deployments:
        print(f"  • {name:12} ({url:20}) - {domain}")

    print("\n" + "="*60)
    print("CUSTOM DOMAIN SETUP COMPLETE!")
    print("="*60)
    print("\nNext steps:")
    print("1. Choose a hosting platform from above")
    print("2. Follow the deployment instructions")
    print("3. Add your custom domain in the platform dashboard")
    print("4. Update DNS records as instructed")
    print("5. Your Kiddios will be live at https://yourdomain.com")
    print("\nFor detailed instructions, see DOMAIN_SETUP.md")

if __name__ == '__main__':
    main()