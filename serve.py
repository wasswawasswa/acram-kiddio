#!/usr/bin/env python3
"""
Simple HTTP Server for Kiddios Frontend
Serves static files on port 8000
"""

import http.server
import socketserver
import os
import sys
from pathlib import Path

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Handle root path
        if self.path == '/':
            self.path = '/kiddios.html'

        # Handle CORS for API calls
        if self.path.startswith('/api/'):
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
            self.end_headers()

            # Mock API responses for demo purposes
            if self.path == '/api/health':
                response = '{"status": "healthy", "mode": "static-server", "message": "Frontend served by simple HTTP server. Backend features require Flask server."}'
            elif self.path == '/api/auth/session':
                response = '{"authenticated": false, "session_active": false, "message": "Backend required for authentication"}'
            else:
                response = '{"error": "Backend API required for this feature", "message": "Start Flask server with: python run.py"}'

            self.wfile.write(response.encode())
            return

        return super().do_GET()

    def log_message(self, format, *args):
        # Custom logging
        print(f"🌐 [HTTP Server] {format % args}")

def main():
    """Start the simple HTTP server"""
    port = 8000

    # Change to the directory containing kiddios.html
    current_dir = Path(__file__).parent
    os.chdir(current_dir)

    # Check if kiddios.html exists
    if not Path('kiddios.html').exists():
        print("❌ Error: kiddios.html not found in current directory")
        print("💡 Make sure you're running this from the Kiddios project root")
        sys.exit(1)

    # Create server
    with socketserver.TCPServer(("", port), CustomHTTPRequestHandler) as httpd:
        print("🎭 Kiddios Simple HTTP Server")
        print("=" * 50)
        print(f"📁 Serving files from: {current_dir}")
        print(f"🌐 Server running at: http://localhost:{port}")
        print(f"🏠 Frontend: http://localhost:{port}/kiddios.html")
        print("=" * 50)
        print("⚠️  NOTE: This is a STATIC FILE SERVER")
        print("🔧 Full features require Flask backend:")
        print("   python run.py  # For complete functionality")
        print("=" * 50)
        print("Press Ctrl+C to stop the server")

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n👋 Server stopped")
            httpd.shutdown()

if __name__ == '__main__':
    main()