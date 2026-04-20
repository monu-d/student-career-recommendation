"""
Projects and Certifications routes for PENGYPATH backend
Handles projects and certifications management
"""
from flask import Blueprint, request, jsonify
from database import execute_query, execute_insert, execute_update, execute_delete
from utils import format_response, decode_token

projects_bp = Blueprint('projects', __name__, url_prefix='/api/projects')


def get_user_from_token(token):
    """Helper function to get user from JWT token"""
    payload = decode_token(token)
    if not payload:
        return None
    return payload['user_id']


# Projects Routes

@projects_bp.route('/list', methods=['GET'])
def get_projects():
    """Get all projects for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        projects = execute_query(
            """SELECT * FROM projects WHERE user_id = %s ORDER BY created_at DESC""",
            (user_id,),
            dictionary=True
        )
        
        return jsonify(format_response(True, 'Projects retrieved successfully', projects)), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to retrieve projects: {str(e)}')), 500


@projects_bp.route('/add', methods=['POST'])
def add_project():
    """Add a new project for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        data = request.get_json()
        
        # Validate required fields
        if not data.get('project_title'):
            return jsonify(format_response(False, 'Project title is required')), 400
        
        project_id = execute_insert(
            """INSERT INTO projects (user_id, project_title, project_description, tools_used, 
            project_status, live_demo_url, github_url)
            VALUES (%s, %s, %s, %s, %s, %s, %s)""",
            (
                user_id,
                data['project_title'],
                data.get('project_description'),
                data.get('tools_used'),
                data.get('project_status', 'planned'),
                data.get('live_demo_url'),
                data.get('github_url')
            )
        )
        
        return jsonify(format_response(True, 'Project added successfully', {'project_id': project_id})), 201
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to add project: {str(e)}')), 500


@projects_bp.route('/<int:project_id>', methods=['PUT'])
def update_project(project_id):
    """Update a project"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        data = request.get_json()
        
        # Build update query dynamically
        update_fields = []
        params = []
        
        allowed_fields = {
            'project_title', 'project_description', 'tools_used',
            'project_status', 'live_demo_url', 'github_url'
        }
        
        for field in allowed_fields:
            if field in data:
                update_fields.append(f"{field} = %s")
                params.append(data[field])
        
        if not update_fields:
            return jsonify(format_response(False, 'No valid fields to update')), 400
        
        params.extend([project_id, user_id])
        query = f"UPDATE projects SET {', '.join(update_fields)} WHERE project_id = %s AND user_id = %s"
        
        affected_rows = execute_update(query, tuple(params))
        
        if affected_rows > 0:
            return jsonify(format_response(True, 'Project updated successfully')), 200
        else:
            return jsonify(format_response(False, 'Project not found or no changes made')), 404
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to update project: {str(e)}')), 500


@projects_bp.route('/<int:project_id>', methods=['DELETE'])
def delete_project(project_id):
    """Delete a project"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        affected_rows = execute_delete(
            "DELETE FROM projects WHERE project_id = %s AND user_id = %s",
            (project_id, user_id)
        )
        
        if affected_rows > 0:
            return jsonify(format_response(True, 'Project deleted successfully')), 200
        else:
            return jsonify(format_response(False, 'Project not found')), 404
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to delete project: {str(e)}')), 500


# Certifications Routes

@projects_bp.route('/certifications/list', methods=['GET'])
def get_certifications():
    """Get all certifications for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        certifications = execute_query(
            """SELECT * FROM certifications WHERE user_id = %s ORDER BY date_obtained DESC""",
            (user_id,),
            dictionary=True
        )
        
        return jsonify(format_response(True, 'Certifications retrieved successfully', certifications)), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to retrieve certifications: {str(e)}')), 500


@projects_bp.route('/certifications/add', methods=['POST'])
def add_certification():
    """Add a new certification for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        data = request.get_json()
        
        # Validate required fields
        if not data.get('certification_name'):
            return jsonify(format_response(False, 'Certification name is required')), 400
        
        certification_id = execute_insert(
            """INSERT INTO certifications (user_id, certification_name, issuing_organization, 
            date_obtained, credential_id, verification_url)
            VALUES (%s, %s, %s, %s, %s, %s)""",
            (
                user_id,
                data['certification_name'],
                data.get('issuing_organization'),
                data.get('date_obtained'),
                data.get('credential_id'),
                data.get('verification_url')
            )
        )
        
        return jsonify(format_response(True, 'Certification added successfully', {'certification_id': certification_id})), 201
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to add certification: {str(e)}')), 500


@projects_bp.route('/certifications/<int:certification_id>', methods=['PUT'])
def update_certification(certification_id):
    """Update a certification"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        data = request.get_json()
        
        # Build update query dynamically
        update_fields = []
        params = []
        
        allowed_fields = {
            'certification_name', 'issuing_organization', 'date_obtained',
            'credential_id', 'verification_url'
        }
        
        for field in allowed_fields:
            if field in data:
                update_fields.append(f"{field} = %s")
                params.append(data[field])
        
        if not update_fields:
            return jsonify(format_response(False, 'No valid fields to update')), 400
        
        params.extend([certification_id, user_id])
        query = f"UPDATE certifications SET {', '.join(update_fields)} WHERE certification_id = %s AND user_id = %s"
        
        affected_rows = execute_update(query, tuple(params))
        
        if affected_rows > 0:
            return jsonify(format_response(True, 'Certification updated successfully')), 200
        else:
            return jsonify(format_response(False, 'Certification not found or no changes made')), 404
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to update certification: {str(e)}')), 500


@projects_bp.route('/certifications/<int:certification_id>', methods=['DELETE'])
def delete_certification(certification_id):
    """Delete a certification"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        affected_rows = execute_delete(
            "DELETE FROM certifications WHERE certification_id = %s AND user_id = %s",
            (certification_id, user_id)
        )
        
        if affected_rows > 0:
            return jsonify(format_response(True, 'Certification deleted successfully')), 200
        else:
            return jsonify(format_response(False, 'Certification not found')), 404
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to delete certification: {str(e)}')), 500
