"""
Student profile routes for PENGYPATH backend
Handles student information management
"""
from flask import Blueprint, request, jsonify
from database import execute_query, execute_update
from utils import format_response, decode_token

student_bp = Blueprint('student', __name__, url_prefix='/api/student')


def get_user_from_token(token):
    """Helper function to get user from JWT token"""
    payload = decode_token(token)
    if not payload:
        return None
    return payload['user_id']


@student_bp.route('/profile', methods=['GET'])
def get_student_profile():
    """Get student profile for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        profile = execute_query(
            """SELECT * FROM student_profiles WHERE user_id = %s""",
            (user_id,),
            dictionary=True
        )
        
        if not profile:
            return jsonify(format_response(False, 'Profile not found')), 404
        
        return jsonify(format_response(True, 'Profile retrieved successfully', profile[0])), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to retrieve profile: {str(e)}')), 500


@student_bp.route('/profile', methods=['PUT'])
def update_student_profile():
    """Update student profile for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        data = request.get_json()
        
        # Check if profile exists, if not create it
        existing_profile = execute_query(
            """SELECT user_id FROM student_profiles WHERE user_id = %s""",
            (user_id,),
            dictionary=True
        )
        
        if not existing_profile:
            # Create new profile
            insert_fields = ['user_id']
            insert_values = [user_id]
            insert_placeholders = ['%s']
            
            field_mapping = {
                'full_name': 'full_name',
                'email': 'email',
                'phone': 'phone',
                'date_of_birth': 'date_of_birth',
                'education_level': 'education_level',
                'field_of_study': 'field_of_study',
                'graduation_year': 'graduation_year',
                'education_gap': 'education_gap',
                'bio': 'bio',
                'linkedin_profile': 'linkedin_profile',
                'portfolio_website': 'portfolio_website'
            }
            
            # Map user-friendly education levels to database ENUM values
            education_level_mapping = {
                "High School": "high-school",
                "Diploma": "diploma", 
                "Bachelor's Degree": "bachelors",
                "Bachelor Degree": "bachelors",
                "Master's Degree": "masters",
                "Master Degree": "masters",
                "PhD": "phd",
                "Ph.D.": "phd",
                "Doctorate": "phd",
                "Other": "other"
            }
            
            for frontend_field, db_field in field_mapping.items():
                if frontend_field in data and data[frontend_field]:
                    value = data[frontend_field]
                    
                    # Handle empty date values
                    if frontend_field == 'date_of_birth' and (not value or (isinstance(value, str) and value.strip() == '')):
                        continue  # Skip empty dates
                    
                    # Map education level if needed
                    if frontend_field == 'education_level':
                        if value in education_level_mapping:
                            value = education_level_mapping[value]
                        else:
                            print(f"Invalid education level during insert: {value}, skipping")
                            continue  # Skip invalid education levels
                    
                    # Handle empty numeric values
                    if frontend_field in ['graduation_year', 'education_gap'] and (not value or (isinstance(value, str) and value.strip() == '')):
                        continue  # Skip empty numeric values
                    
                    insert_fields.append(db_field)
                    insert_values.append(value)
                    insert_placeholders.append('%s')
            
            query = f"INSERT INTO student_profiles ({', '.join(insert_fields)}) VALUES ({', '.join(insert_placeholders)})"
            execute_update(query, tuple(insert_values))
            
            return jsonify(format_response(True, 'Profile created successfully')), 201
        else:
            # Update existing profile
            update_fields = []
            params = []
            
            field_mapping = {
                'full_name': 'full_name',
                'email': 'email',
                'phone': 'phone',
                'date_of_birth': 'date_of_birth',
                'education_level': 'education_level',
                'field_of_study': 'field_of_study',
                'graduation_year': 'graduation_year',
                'education_gap': 'education_gap',
                'bio': 'bio',
                'linkedin_profile': 'linkedin_profile',
                'portfolio_website': 'portfolio_website'
            }
            
            # Map user-friendly education levels to database ENUM values
            education_level_mapping = {
                "High School": "high-school",
                "Diploma": "diploma", 
                "Bachelor's Degree": "bachelors",
                "Bachelor Degree": "bachelors",
                "Master's Degree": "masters",
                "Master Degree": "masters",
                "PhD": "phd",
                "Ph.D.": "phd",
                "Doctorate": "phd",
                "Other": "other"
            }
            
            for frontend_field, db_field in field_mapping.items():
                if frontend_field in data:
                    value = data[frontend_field]
                    
                    # Handle empty date values
                    if frontend_field == 'date_of_birth' and (not value or (isinstance(value, str) and value.strip() == '')):
                        continue  # Skip empty dates
                    
                    # Map education level if needed
                    if frontend_field == 'education_level':
                        if value in education_level_mapping:
                            value = education_level_mapping[value]
                        else:
                            print(f"Invalid education level: {value}, skipping")
                            continue  # Skip invalid education levels
                    
                    # Handle empty numeric values
                    if frontend_field in ['graduation_year', 'education_gap'] and (not value or (isinstance(value, str) and value.strip() == '')):
                        continue  # Skip empty numeric values
                    
                    update_fields.append(f"{db_field} = %s")
                    params.append(value)
            
            if not update_fields:
                return jsonify(format_response(False, 'No valid fields to update')), 400
            
            params.append(user_id)
            query = f"UPDATE student_profiles SET {', '.join(update_fields)} WHERE user_id = %s"
            
            affected_rows = execute_update(query, tuple(params))
            
            if affected_rows > 0:
                return jsonify(format_response(True, 'Profile updated successfully')), 200
            else:
                print(f"⚠️ Student profile update affected 0 rows for user_id={user_id}")
                return jsonify(format_response(False, 'Profile not found or no changes made')), 404
        
    except Exception as e:
        print(f"❌ Student profile save failed for user_id={user_id if 'user_id' in locals() else 'unknown'}: {str(e)}")
        return jsonify(format_response(False, f'Failed to update profile: {str(e)}')), 500


@student_bp.route('/info', methods=['GET'])
def get_student_info():
    """Get combined student information from users and student_profiles tables"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        # Get user basic info
        user = execute_query(
            """SELECT user_id, username, firstname, lastname, email, phone, created_at 
            FROM users WHERE user_id = %s""",
            (user_id,),
            dictionary=True
        )
        
        if not user:
            return jsonify(format_response(False, 'User not found')), 404
        
        # Get student profile
        profile = execute_query(
            """SELECT * FROM student_profiles WHERE user_id = %s""",
            (user_id,),
            dictionary=True
        )
        
        # Combine data
        student_info = user[0]
        if profile:
            student_info.update(profile[0])
        
        return jsonify(format_response(True, 'Student info retrieved successfully', student_info)), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to retrieve student info: {str(e)}')), 500
