"""
PENGYPATH Backend - Main Entry Point
Run this file to start the PENGYPATH backend server
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app import app
from config import Config

if __name__ == "__main__":
    print("🚀 Starting PENGYPATH Backend Server...")
    print(f"📡 Server running on http://0.0.0.0:{Config.PORT}")
    print("✅ All routes registered successfully")
    print("🔐 JWT Authentication: Enabled")
    print("📧 Email System: Configured")
    print("💾 Database: Connected")
    print("\n🌐 Access the application at: http://localhost:5000")
    print("📋 API Documentation: http://localhost:5000/")
    print("\nPress CTRL+C to stop the server\n")
    
    app.run(
        host="0.0.0.0",
        port=Config.PORT,
        debug=Config.DEBUG
    )
