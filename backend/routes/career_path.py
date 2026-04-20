"""
Career Path Analyzer routes for PENGYPATH backend
Handles career path analysis based on user skills using OpenRouter API
"""

from flask import Blueprint, request, jsonify
from database import execute_query, execute_insert, execute_update
from utils import format_response, decode_token
import json
import logging
import os
from openai import OpenAI

career_path_bp = Blueprint('career_path', __name__, url_prefix='/api/career-path')

logging.basicConfig(level=logging.INFO)

# Initialize OpenRouter API
openrouter_api_key = os.getenv('OPENROUTER_API_KEY')
if not openrouter_api_key:
    print("WARNING: OPENROUTER_API_KEY not found in environment variables")
else:
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=openrouter_api_key
    )


def get_user_from_token(token):
    """Helper function to get user from JWT token"""
    payload = decode_token(token)
    return payload['user_id'] if payload else None


def get_user_profile(user_id):
    """Get user profile data"""
    try:
        data = execute_query(
            """SELECT * FROM student_profiles WHERE user_id=%s""",
            (user_id,),
            dictionary=True
        )
        return data[0] if data else None
    except Exception as e:
        logging.error(e)
        return None


def get_user_skills(user_id):
    """Get user skills for career path analysis"""
    try:
        technical_skills = execute_query(
            """SELECT skill_name FROM technical_skills WHERE user_id=%s""",
            (user_id,),
            dictionary=True
        )
        
        soft_skills = execute_query(
            """SELECT skill_name FROM soft_skills WHERE user_id=%s""",
            (user_id,),
            dictionary=True
        )
        
        tech_skill_list = [skill['skill_name'] for skill in technical_skills]
        soft_skill_list = [skill['skill_name'] for skill in soft_skills]
        
        return tech_skill_list, soft_skill_list
    except Exception as e:
        logging.error(e)
        return [], []


@career_path_bp.route('/analyze', methods=['POST'])
def analyze_career_path():
    """
    Career Path Analyzer
    Analyzes user's skills and suggests 2-3 best career paths
    One-time analysis per user
    """
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)

        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401

        # Get user's technical skills
        technical_skills = execute_query(
            """SELECT skill_name, proficiency_level FROM technical_skills 
               WHERE user_id=%s ORDER BY proficiency_level DESC""",
            (user_id,),
            dictionary=True
        )

        # Get user's soft skills
        soft_skills = execute_query(
            """SELECT skill_name, proficiency_level FROM soft_skills 
               WHERE user_id=%s ORDER BY proficiency_level DESC""",
            (user_id,),
            dictionary=True
        )

        # Get user profile
        profile = get_user_profile(user_id) or {}

        # Prepare skill data
        tech_skill_list = [
            f"{s['skill_name']} (Level: {s['proficiency_level']})"
            for s in technical_skills if s.get('skill_name')
        ]

        soft_skill_list = [
            f"{s['skill_name']} (Level: {s['proficiency_level']})"
            for s in soft_skills if s.get('skill_name')
        ]

        # Check if user already has career analysis (one-time analysis)
        existing_analysis = execute_query(
            """SELECT * FROM career_path_analysis WHERE user_id=%s 
               ORDER BY created_at DESC LIMIT 1""",
            (user_id,),
            dictionary=True
        )

        if existing_analysis:
            # Return existing analysis
            return jsonify(format_response(True, 'Career path analysis retrieved', {
                'career_paths': json.loads(existing_analysis[0]['career_paths']),
                'analysis_date': existing_analysis[0]['created_at'].isoformat() if existing_analysis[0].get('created_at') else None,
                'is_cached': True
            })), 200

        # AI Analysis Prompt
        prompt = f"""
Analyze the following user profile and suggest exactly 2-3 best career paths in IT/Software domain:

Technical Skills: {', '.join(tech_skill_list) if tech_skill_list else 'None specified'}
Soft Skills: {', '.join(soft_skill_list) if soft_skill_list else 'None specified'}
User Profile Context:
- Education Level: {profile.get('education_level', 'Not specified')}
- Field of Study: {profile.get('field_of_study', 'Not specified')}
Bio: {profile.get('bio', 'Not specified')}

Return ONLY strict JSON array with this exact structure:
[
  {{
    "career_name": "Software Developer",
    "match_score": 85,
    "reason": "Based on your strong JavaScript and Python skills...",
    "required_skills_to_improve": ["React.js", "Node.js", "AWS"],
    "salary_range": "$60,000 - $120,000",
    "growth_potential": "High"
  }}
]

Career names should be specific IT roles like: Software Developer, Frontend Developer, Backend Developer, Full Stack Developer, Data Analyst, Data Scientist, DevOps Engineer, Cloud Engineer, Cybersecurity Analyst, AI/ML Engineer, QA Engineer, Mobile Developer, etc.
Match score should be 0-100 based on skill fit.
"""

        try:
            # Call OpenRouter API
            response = client.chat.completions.create(
                model="meta-llama/llama-3.3-70b-instruct:free",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1000
            )

            result = response.choices[0].message.content

            # Parse JSON response
            def extract_json_array(text):
                try:
                    text = text.strip()
                    if text.startswith("```"):
                        text = text.split("```")[1]
                        if text.startswith("json"):
                            text = text[4:]
                    text = text.strip()
                    start = text.find('[')
                    end = text.rfind(']')
                    if start != -1 and end != -1:
                        snippet = text[start:end+1]
                        return json.loads(snippet)
                except Exception as e:
                    logging.error(f"JSON parse error: {e}")
                return None

            career_paths = extract_json_array(result)

            if not career_paths:
                # Fallback to basic career paths if AI fails
                career_paths = generate_fallback_career_paths(technical_skills, soft_skills, profile)
        except Exception as e:
            logging.error(f"OpenRouter API error: {e}")
            career_paths = generate_fallback_career_paths(technical_skills, soft_skills, profile)

        # Limit to 2-3 career paths
        career_paths = career_paths[:3]

        # Store analysis in database
        analysis_id = execute_insert(
            """INSERT INTO career_path_analysis 
            (user_id, technical_skills, soft_skills, career_paths, profile_data)
            VALUES (%s, %s, %s, %s, %s)""",
            (
                user_id,
                json.dumps(tech_skill_list),
                json.dumps(soft_skill_list),
                json.dumps(career_paths),
                json.dumps({
                    'education_level': profile.get('education_level'),
                    'field_of_study': profile.get('field_of_study')
                })
            )
        )

        # Store career recommendations for future use
        for career in career_paths:
            career_name = career.get('career_name', '')
            if not career_name:
                continue

            # Check if career path exists in database
            path = execute_query(
                "SELECT career_path_id FROM career_paths WHERE LOWER(career_name)=LOWER(%s) LIMIT 1",
                (career_name,),
                dictionary=True
            )

            if not path:
                path = execute_query(
                    "SELECT career_path_id FROM career_paths WHERE LOWER(career_name) LIKE LOWER(%s) LIMIT 1",
                    (f"%{career_name}%",),
                    dictionary=True
                )

            if path:
                execute_insert(
                    """INSERT INTO career_recommendations 
                    (user_id, career_path_id, match_score, recommendation_reason)
                    VALUES (%s, %s, %s, %s)""",
                    (user_id, path[0]["career_path_id"], int(career.get("match_score", 0)), career.get("reason", ""))
                )

        return jsonify(format_response(True, 'Career path analysis completed', {
            'career_paths': career_paths,
            'analysis_id': analysis_id,
            'is_cached': False
        })), 201

    except Exception as e:
        logging.error(f"Career path analysis error: {e}")
        return jsonify(format_response(False, f'Analysis failed: {str(e)}')), 500


def generate_fallback_career_paths(technical_skills, soft_skills, profile):
    """Generate fallback career paths based on skills and profile"""
    tech_skill_names = [s['skill_name'].lower() for s in technical_skills]
    
    # Generate career paths based on skills
    career_paths = []
    
    # Default career paths
    career_paths.append({
        "career_name": "Software Developer",
        "match_score": 85,
        "reason": "Based on your technical skills and educational background",
        "required_skills_to_improve": ["Advanced Programming", "System Design", "Cloud Computing"],
        "salary_range": "$60,000 - $120,000",
        "growth_potential": "High"
    })
    
    career_paths.append({
        "career_name": "Data Analyst",
        "match_score": 78,
        "reason": "Your analytical skills and technical foundation support data analysis",
        "required_skills_to_improve": ["SQL", "Data Visualization", "Statistics"],
        "salary_range": "$55,000 - $95,000",
        "growth_potential": "Medium"
    })
    
    career_paths.append({
        "career_name": "Web Developer",
        "match_score": 75,
        "reason": "Your web development skills provide a strong foundation",
        "required_skills_to_improve": ["JavaScript Frameworks", "Backend Development", "DevOps"],
        "salary_range": "$50,000 - $100,000",
        "growth_potential": "High"
    })
    
    return career_paths


@career_path_bp.route('/history', methods=['GET'])
def get_analysis_history():
    """Get career path analysis history for user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)

        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401

        history = execute_query(
            """SELECT * FROM career_path_analysis 
               WHERE user_id=%s ORDER BY created_at DESC""",
            (user_id,),
            dictionary=True
        )

        return jsonify(format_response(True, 'Analysis history retrieved', history)), 200

    except Exception as e:
        logging.error(e)
        return jsonify(format_response(False, f'Failed to retrieve history: {str(e)}')), 500


@career_path_bp.route('/reanalyze', methods=['POST'])
def reanalyze_career_path():
    """Force re-analysis (updates existing analysis)"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)

        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401

        # Delete existing analysis to force new one
        execute_update(
            "DELETE FROM career_path_analysis WHERE user_id=%s",
            (user_id,)
        )

        # Call analyze again
        return analyze_career_path()

    except Exception as e:
        logging.error(e)
        return jsonify(format_response(False, f'Re-analysis failed: {str(e)}')), 500
