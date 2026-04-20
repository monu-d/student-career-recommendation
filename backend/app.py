"""
Main Flask application for PENGYPATH backend
Integrates all route modules and configuration
"""
import os
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from config import Config
from database import init_db

# Debugging imports
print("Importing route blueprints...")
try:
    from routes.auth import auth_bp
    print("Imported auth_bp successfully.")
    from routes.student import student_bp
    print("Imported student_bp successfully.")
    # from routes.skills import skills_bp
    # print("Imported skills_bp successfully.")
    # from routes.projects import projects_bp
    # print("Imported projects_bp successfully.")
    # from routes.career_path import career_path_bp
    # print("Imported career_path_bp successfully.")
    from routes.recommendations import recommendations_bp
    print("Imported recommendations_bp successfully.")
    from routes.career_roadmaps import career_roadmaps_bp
    print("Imported career_roadmaps_bp successfully.")
    from routes.coding_assessment import coding_assessment_bp
    print("Imported coding_assessment_bp successfully.")
except Exception as e:
    print(f"Error importing blueprints: {e}")
    raise e

# Initialize Flask app
app = Flask(__name__, static_folder='../FRONTEND/templates', static_url_path='/')
CORS(app)  # Enable CORS for all routes

# Debugging database initialization
print("Initializing database connection pool...")
try:
    init_db()
    print("Database connection pool initialized successfully.")
except Exception as e:
    print(f"Error initializing database: {e}")
    raise e

# Register all blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(student_bp)
# app.register_blueprint(skills_bp)
# app.register_blueprint(projects_bp)
# app.register_blueprint(career_path_bp)
app.register_blueprint(recommendations_bp)
app.register_blueprint(career_roadmaps_bp)
app.register_blueprint(coding_assessment_bp)


# Health check endpoint
@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "ok", "service": "PENGYPATH Backend"})


# Root endpoint - Serve index.html
@app.route('/', methods=['GET'])
def root():
    """Root endpoint - serves the index.html landing page"""
    return send_from_directory('../FRONTEND/templates', 'index.html')


# Dashboard endpoint - Serve dashboard page
@app.route('/dashboard', methods=['GET'])
def dashboard():
    """Dashboard endpoint - serves the dashboard-main.html page"""
    return send_from_directory('../FRONTEND/templates', 'dashboard-main.html')


# Index.html endpoint - Serve index page for logout redirect
@app.route('/index.html', methods=['GET'])
def index_html():
    """Index.html endpoint - serves the index.html landing page"""
    return send_from_directory('../FRONTEND/templates', 'index.html')


# API info endpoint
@app.route('/api', methods=['GET'])
def api_info():
    """API information endpoint"""
    return jsonify({
        "service": "PENGYPATH Career Guidance System",
        "version": "1.0.0",
        "endpoints": {
            "auth": "/api/auth/*",
            "student": "/api/student/*",
            "skills": "/api/skills/*",
            "projects": "/api/projects/*",
            "career-path": "/api/career-path/*",
            "recommendations": "/api/recommendations/*",
            "roadmap": "/api/roadmap/*"
        }
    })


# Serve static files (CSS, JS)
@app.route('/style/<path:filename>')
def serve_style(filename):
    """Serve CSS files from FRONTEND/style directory"""
    return send_from_directory('../FRONTEND/style', filename)


@app.route('/js/<path:filename>')
def serve_js(filename):
    """Serve JavaScript files from FRONTEND/js directory"""
    return send_from_directory('../FRONTEND/js', filename)


# Error handlers
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"success": False, "message": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({"success": False, "message": "Internal server error"}), 500


@app.errorhandler(405)
def method_not_allowed(error):
    """Handle 405 errors"""
    return jsonify({"success": False, "message": "Method not allowed"}), 405


if __name__ == "__main__":
    print("🚀 Starting PENGYPATH Backend Server...")
    print(f"📡 Server running on http://0.0.0.0:{Config.PORT}")
    print("✅ All routes registered successfully")
    app.run(host="0.0.0.0", port=Config.PORT, debug=Config.DEBUG)
