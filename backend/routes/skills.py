"""
Skills routes for PENGYPATH backend
Handles technical and soft skills management
"""
from flask import Blueprint, request, jsonify
from database import execute_query, execute_insert, execute_update, execute_delete
from utils import format_response, decode_token

skills_bp = Blueprint('skills', __name__, url_prefix='/api/skills')


def get_user_from_token(token):
    """Helper function to get user from JWT token"""
    payload = decode_token(token)
    if not payload:
        return None
    return payload['user_id']


# Technical Skills Routes

@skills_bp.route('/technical', methods=['GET'])
def get_technical_skills():
    """Get all technical skills for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        skills = execute_query(
            """SELECT * FROM technical_skills WHERE user_id = %s ORDER BY created_at DESC""",
            (user_id,),
            dictionary=True
        )
        
        return jsonify(format_response(True, 'Technical skills retrieved successfully', skills)), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to retrieve technical skills: {str(e)}')), 500


@skills_bp.route('/technical', methods=['POST'])
def add_technical_skill():
    """Add a new technical skill for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        data = request.get_json()
        
        # Validate required fields
        if not data.get('skill_name'):
            return jsonify(format_response(False, 'Skill name is required')), 400
        
        skill_id = execute_insert(
            """INSERT INTO technical_skills (user_id, skill_name, skill_category, proficiency_level)
            VALUES (%s, %s, %s, %s)""",
            (
                user_id,
                data['skill_name'],
                data.get('skill_category', 'other'),
                data.get('proficiency_level', 0)
            )
        )
        
        return jsonify(format_response(True, 'Technical skill added successfully', {'skill_id': skill_id})), 201
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to add technical skill: {str(e)}')), 500


@skills_bp.route('/technical/<int:skill_id>', methods=['PUT'])
def update_technical_skill(skill_id):
    """Update a technical skill"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        data = request.get_json()
        
        # Build update query dynamically
        update_fields = []
        params = []
        
        allowed_fields = {'skill_name', 'skill_category', 'proficiency_level'}
        
        for field in allowed_fields:
            if field in data:
                update_fields.append(f"{field} = %s")
                params.append(data[field])
        
        if not update_fields:
            return jsonify(format_response(False, 'No valid fields to update')), 400
        
        params.extend([skill_id, user_id])
        query = f"UPDATE technical_skills SET {', '.join(update_fields)} WHERE skill_id = %s AND user_id = %s"
        
        affected_rows = execute_update(query, tuple(params))
        
        if affected_rows > 0:
            return jsonify(format_response(True, 'Technical skill updated successfully')), 200
        else:
            return jsonify(format_response(False, 'Skill not found or no changes made')), 404
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to update technical skill: {str(e)}')), 500


@skills_bp.route('/technical/<int:skill_id>', methods=['DELETE'])
def delete_technical_skill(skill_id):
    """Delete a technical skill"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        affected_rows = execute_delete(
            "DELETE FROM technical_skills WHERE skill_id = %s AND user_id = %s",
            (skill_id, user_id)
        )
        
        if affected_rows > 0:
            return jsonify(format_response(True, 'Technical skill deleted successfully')), 200
        else:
            return jsonify(format_response(False, 'Skill not found')), 404
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to delete technical skill: {str(e)}')), 500


# Soft Skills Routes

@skills_bp.route('/soft', methods=['GET'])
def get_soft_skills():
    """Get all soft skills for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        skills = execute_query(
            """SELECT * FROM soft_skills WHERE user_id = %s ORDER BY created_at DESC""",
            (user_id,),
            dictionary=True
        )
        
        return jsonify(format_response(True, 'Soft skills retrieved successfully', skills)), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to retrieve soft skills: {str(e)}')), 500


@skills_bp.route('/soft', methods=['POST'])
def add_soft_skill():
    """Add a new soft skill for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        data = request.get_json()
        
        # Validate required fields
        if not data.get('skill_name'):
            return jsonify(format_response(False, 'Skill name is required')), 400
        
        skill_id = execute_insert(
            """INSERT INTO soft_skills (user_id, skill_name, skill_category, proficiency_level)
            VALUES (%s, %s, %s, %s)""",
            (
                user_id,
                data['skill_name'],
                data.get('skill_category', 'other'),
                data.get('proficiency_level', 0)
            )
        )
        
        return jsonify(format_response(True, 'Soft skill added successfully', {'skill_id': skill_id})), 201
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to add soft skill: {str(e)}')), 500


@skills_bp.route('/soft/<int:skill_id>', methods=['PUT'])
def update_soft_skill(skill_id):
    """Update a soft skill"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        data = request.get_json()
        
        # Build update query dynamically
        update_fields = []
        params = []
        
        allowed_fields = {'skill_name', 'skill_category', 'proficiency_level'}
        
        for field in allowed_fields:
            if field in data:
                update_fields.append(f"{field} = %s")
                params.append(data[field])
        
        if not update_fields:
            return jsonify(format_response(False, 'No valid fields to update')), 400
        
        params.extend([skill_id, user_id])
        query = f"UPDATE soft_skills SET {', '.join(update_fields)} WHERE skill_id = %s AND user_id = %s"
        
        affected_rows = execute_update(query, tuple(params))
        
        if affected_rows > 0:
            return jsonify(format_response(True, 'Soft skill updated successfully')), 200
        else:
            return jsonify(format_response(False, 'Skill not found or no changes made')), 404
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to update soft skill: {str(e)}')), 500


@skills_bp.route('/soft/<int:skill_id>', methods=['DELETE'])
def delete_soft_skill(skill_id):
    """Delete a soft skill"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        affected_rows = execute_delete(
            "DELETE FROM soft_skills WHERE skill_id = %s AND user_id = %s",
            (skill_id, user_id)
        )
        
        if affected_rows > 0:
            return jsonify(format_response(True, 'Soft skill deleted successfully')), 200
        else:
            return jsonify(format_response(False, 'Skill not found')), 404
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to delete soft skill: {str(e)}')), 500


# Combined Skills Route

@skills_bp.route('/all', methods=['GET'])
def get_all_skills():
    """Get all skills (technical and soft) for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        technical_skills = execute_query(
            """SELECT * FROM technical_skills WHERE user_id = %s ORDER BY created_at DESC""",
            (user_id,),
            dictionary=True
        )
        
        soft_skills = execute_query(
            """SELECT * FROM soft_skills WHERE user_id = %s ORDER BY created_at DESC""",
            (user_id,),
            dictionary=True
        )
        
        return jsonify(format_response(True, 'All skills retrieved successfully', {
            'technical_skills': technical_skills,
            'soft_skills': soft_skills
        })), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to retrieve skills: {str(e)}')), 500
