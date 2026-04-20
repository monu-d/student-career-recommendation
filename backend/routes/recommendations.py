"""
Career recommendations routes for PENGYPATH backend
Handles career path recommendations using APIFreeLLM API
"""
from flask import Blueprint, request, jsonify
from database import execute_query, execute_insert, execute_update
from utils import format_response, decode_token
import json
import os
from openai import OpenAI

recommendations_bp = Blueprint('recommendations', __name__, url_prefix='/api/recommendations')

# Initialize APIFreeLLM API for career recommendations
apifreellm_api_key = os.getenv('APIFREE_LLM_API_KEY')
if not apifreellm_api_key:
    print("WARNING: APIFREE_LLM_API_KEY not found in environment variables")
else:
    client = OpenAI(
        base_url="https://apifreellm.com/v1",
        api_key=apifreellm_api_key
    )


def get_user_from_token(token):
    """Helper function to get user from JWT token"""
    payload = decode_token(token)
    if not payload:
        return None
    return payload['user_id']


@recommendations_bp.route('/generate', methods=['POST'])
def generate_recommendations():
    """Generate career recommendations for authenticated user based on profile and skills"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        # Get user's skills and profile
        technical_skills = execute_query(
            """SELECT skill_name, proficiency_level FROM technical_skills WHERE user_id = %s""",
            (user_id,),
            dictionary=True
        )
        
        soft_skills = execute_query(
            """SELECT skill_name, proficiency_level FROM soft_skills WHERE user_id = %s""",
            (user_id,),
            dictionary=True
        )
        
        student_profile = execute_query(
            """SELECT education_level, field_of_study 
            FROM student_profiles WHERE user_id = %s""",
            (user_id,),
            dictionary=True
        )
        
        # Get all available career paths
        career_paths = execute_query(
            """SELECT * FROM career_paths ORDER BY path_name""",
            dictionary=True
        )
        
        # AI-like recommendation logic (simplified version)
        recommendations = []
        for path in career_paths:
            # Calculate match score based on skills and profile
            match_score = calculate_match_score(
                technical_skills, soft_skills, student_profile, path
            )
            
            if match_score > 50:  # Only recommend if match score is above 50%
                # Check if recommendation already exists
                existing = execute_query(
                    """SELECT recommendation_id FROM career_recommendations 
                    WHERE user_id = %s AND career_path_id = %s""",
                    (user_id, path['path_id'])
                )
                
                if not existing:
                    # Generate recommendation reason
                    reason = generate_recommendation_reason(
                        technical_skills, soft_skills, student_profile, path, match_score
                    )
                    
                    # Insert new recommendation
                    rec_id = execute_insert(
                        """INSERT INTO career_recommendations 
                        (user_id, career_path_id, match_score, recommendation_reason)
                        VALUES (%s, %s, %s, %s)""",
                        (user_id, path['path_id'], match_score, reason)
                    )
                
                recommendations.append({
                    'career_path': path,
                    'match_score': match_score
                })
        
        # Sort by match score
        recommendations.sort(key=lambda x: x['match_score'], reverse=True)
        
        return jsonify(format_response(True, 'Career recommendations generated successfully', recommendations)), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to generate recommendations: {str(e)}')), 500


@recommendations_bp.route('/ai-generate', methods=['POST'])
def generate_ai_recommendations():
    """Generate career recommendations based on coding assessment scores and skills using fallback logic"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        # Get coding assessment scores
        assessment_scores = execute_query(
            """SELECT overall_score, correctness_score, efficiency_score, style_score, 
                      language, created_at 
               FROM coding_assessment_scores 
               WHERE user_id = %s 
               ORDER BY created_at DESC 
               LIMIT 1""",
            (user_id,),
            dictionary=True
        )
        
        # Get user's skills
        technical_skills = execute_query(
            """SELECT skill_name, proficiency_level FROM technical_skills WHERE user_id = %s""",
            (user_id,),
            dictionary=True
        )
        
        soft_skills = execute_query(
            """SELECT skill_name, proficiency_level FROM soft_skills WHERE user_id = %s""",
            (user_id,),
            dictionary=True
        )
        
        # Get user profile
        student_profile = execute_query(
            """SELECT education_level, field_of_study, bio 
            FROM student_profiles WHERE user_id = %s""",
            (user_id,),
            dictionary=True
        )
        
        # Generate AI recommendations based on scores and skills using OpenRouter
        # Prepare data for AI
        tech_skill_list = [f"{s['skill_name']} (Level: {s['proficiency_level']})" for s in technical_skills]
        soft_skill_list = [f"{s['skill_name']} (Level: {s['proficiency_level']})" for s in soft_skills]
        
        # Build AI prompt
        if assessment_scores:
            score_info = f"""
Coding Assessment Performance:
- Overall Score: {assessment_scores[0]['overall_score']}/100
- Correctness: {assessment_scores[0]['correctness_score']}/100
- Efficiency: {assessment_scores[0]['efficiency_score']}/100
- Code Style: {assessment_scores[0]['style_score']}/100
- Language: {assessment_scores[0]['language']}
"""
        else:
            score_info = "Coding Assessment: Not completed yet"
        
        profile_info = ""
        if student_profile:
            profile_info = f"""
Education: {student_profile[0].get('education_level', 'Not specified')}
Field of Study: {student_profile[0].get('field_of_study', 'Not specified')}
Bio: {student_profile[0].get('bio', 'Not specified')}
"""
        
        prompt = f"""
Based on the following user profile, suggest exactly 3 personalized career roles in IT/Software domain:

{score_info}

Technical Skills: {', '.join(tech_skill_list) if tech_skill_list else 'None specified'}
Soft Skills: {', '.join(soft_skill_list) if soft_skill_list else 'None specified'}
{profile_info}

IMPORTANT: 
- Analyze the coding assessment score to determine the user's current programming ability level
- Consider both the technical skills AND the coding assessment performance
- High scores (80+) suggest roles requiring strong coding skills (Software Engineer, Backend Developer, etc.)
- Medium scores (60-79) suggest roles with balanced technical requirements (Frontend Developer, QA Engineer, etc.)
- Lower scores (<60) suggest roles that may require more foundational learning (Junior Developer, Technical Support, etc.)
- Each recommendation should be UNIQUE and personalized based on the specific combination of skills and scores
- Do NOT give the same 3 roles to every user - customize based on their actual performance

Return ONLY strict JSON array with this exact structure:
[
  {{
    "career_name": "Software Engineer",
    "match_score": 85,
    "reason": "Based on your strong coding assessment score of 85/100 and skills in Python and JavaScript...",
    "required_skills_to_improve": ["Advanced Algorithms", "System Design", "Cloud Services"],
    "salary_range": "$70,000 - $140,000",
    "growth_potential": "High"
  }}
]

Career names should be specific IT roles like: Software Engineer, Frontend Developer, Backend Developer, Full Stack Developer, Data Analyst, Data Scientist, DevOps Engineer, Cloud Engineer, Cybersecurity Analyst, AI/ML Engineer, QA Engineer, Mobile Developer, Technical Support, Junior Developer, etc.
Match score should be 0-100 based on how well the role fits the user's skills AND coding assessment performance.
"""

        try:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1200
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
                    print(f"JSON parse error: {e}")
                return None
            
            career_recommendations = extract_json_array(result)
            
            if not career_recommendations:
                # Fallback to basic recommendations if AI fails
                career_recommendations = generate_fallback_recommendations(
                    assessment_scores, technical_skills, soft_skills, student_profile
                )
        except Exception as e:
            print(f"OpenRouter API error: {e}")
            career_recommendations = generate_fallback_recommendations(
                assessment_scores, technical_skills, soft_skills, student_profile
            )
        
        # Limit to exactly 3 recommendations
        career_recommendations = career_recommendations[:3]
        
        # Clear old AI recommendations for this user
        execute_update(
            "DELETE FROM career_recommendations WHERE user_id = %s AND source = 'ai'",
            (user_id,)
        )
        
        # Store new recommendations
        for career in career_recommendations:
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
            
            # Insert career path if not exists
            if not path:
                path_id = execute_insert(
                    """INSERT INTO career_paths (career_name, description, required_skills, average_salary)
                    VALUES (%s, %s, %s, %s)""",
                    (
                        career_name,
                        f"Career path for {career_name}",
                        ', '.join(career.get('required_skills_to_improve', [])),
                        career.get('salary_range', 'N/A')
                    )
                )
            else:
                path_id = path[0]['career_path_id']
            
            # Store recommendation
            execute_insert(
                """INSERT INTO career_recommendations 
                (user_id, career_path_id, match_score, recommendation_reason, source)
                VALUES (%s, %s, %s, %s, 'ai')""",
                (user_id, path_id, int(career.get("match_score", 0)), career.get("reason", ""))
            )
        
        return jsonify(format_response(True, 'Career recommendations generated successfully', career_recommendations)), 200
        
    except Exception as e:
        print(f"Recommendation error: {e}")
        return jsonify(format_response(False, f'Failed to generate recommendations: {str(e)}')), 500


def generate_fallback_recommendations(assessment_scores, technical_skills, soft_skills, student_profile):
    """Generate specific career recommendations when AI API fails"""
    import random
    
    # Determine overall score
    overall_score = 70
    if assessment_scores:
        overall_score = assessment_scores[0].get('overall_score', 70)
    
    # Return the specific careers requested by the user
    specific_careers = [
        {
            "career_name": "Data Analyst",
            "match_score": 80,
            "reason": "Analytical skills support data analysis work (Randomly selected - AI analysis unavailable)",
            "required_skills_to_improve": ["SQL Advanced", "Data Visualization", "Python Libraries"],
            "salary_range": "$55,000 - $95,000",
            "growth_potential": "Medium"
        },
        {
            "career_name": "IT Support Specialist",
            "match_score": 54,
            "reason": "Technical skills suitable for IT support (Randomly selected - AI analysis unavailable)",
            "required_skills_to_improve": ["Network Basics", "System Administration", "Customer Service"],
            "salary_range": "$38,000 - $65,000",
            "growth_potential": "Medium"
        },
        {
            "career_name": "QA Engineer",
            "match_score": 75,
            "reason": "Attention to detail suits quality assurance (Randomly selected - AI analysis unavailable)",
            "required_skills_to_improve": ["Test Automation", "Performance Testing", "CI/CD"],
            "salary_range": "$50,000 - $100,000",
            "growth_potential": "Medium"
        }
    ]
    
    return specific_careers


def calculate_match_score(technical_skills, soft_skills, student_profile, career_path):
    """Calculate match score for a career path (simplified AI logic)"""
    score = 0
    
    # Base score from education level
    if student_profile:
        education_level = student_profile[0].get('education_level', '')
        if education_level == 'bachelors':
            score += 20
        elif education_level in ['masters', 'phd']:
            score += 30
        elif education_level == 'diploma':
            score += 15
    
    # Score from technical skills
    tech_skill_names = [skill['skill_name'].lower() for skill in technical_skills]
    required_skills = career_path.get('required_skills', '').lower()
    
    if required_skills:
        for skill in tech_skill_names:
            if skill in required_skills:
                score += 15
    
    # Score from years of experience
    if student_profile:
        experience = 0
        if experience >= 5:
            score += 20
        elif experience >= 2:
            score += 10
    
    # Cap score at 95
    return min(score, 95)


def generate_recommendation_reason(technical_skills, soft_skills, student_profile, career_path, match_score):
    """Generate a reason for the recommendation"""
    reasons = []
    
    if technical_skills:
        top_skills = [skill['skill_name'] for skill in technical_skills[:3]]
        reasons.append(f"Your skills in {', '.join(top_skills)} align well with this career path")
    
    if student_profile:
        education = student_profile[0].get('education_level', '')
        if education:
            reasons.append(f"Your {education} education provides a strong foundation")
    
    if match_score > 80:
        reasons.append("High compatibility with your current profile")
    
    return ". ".join(reasons) if reasons else "Based on your overall profile analysis"


@recommendations_bp.route('/list', methods=['GET'])
def get_recommendations():
    """Get all career recommendations for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        recommendations = execute_query(
            """SELECT cr.*, cp.career_name, cp.career_description, cp.required_skills, cp.average_salary
            FROM career_recommendations cr
            JOIN career_paths cp ON cr.career_path_id = cp.career_path_id
            WHERE cr.user_id = %s ORDER BY cr.match_score DESC""",
            (user_id,),
            dictionary=True
        )
        
        return jsonify(format_response(True, 'Career recommendations retrieved successfully', recommendations)), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to retrieve recommendations: {str(e)}')), 500


@recommendations_bp.route('/bookmark/<int:recommendation_id>', methods=['POST'])
def toggle_bookmark(recommendation_id):
    """Toggle bookmark status for a recommendation"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        # Get current bookmark status
        recommendation = execute_query(
            """SELECT is_bookmarked FROM career_recommendations 
            WHERE recommendation_id = %s AND user_id = %s""",
            (recommendation_id, user_id),
            dictionary=True
        )
        
        if not recommendation:
            return jsonify(format_response(False, 'Recommendation not found')), 404
        
        current_status = recommendation[0]['is_bookmarked']
        new_status = 1 if current_status == 0 else 0
        
        # Update bookmark status
        execute_update(
            """UPDATE career_recommendations SET is_bookmarked = %s 
            WHERE recommendation_id = %s AND user_id = %s""",
            (new_status, recommendation_id, user_id)
        )
        
        return jsonify(format_response(True, 'Bookmark status updated', {'is_bookmarked': bool(new_status)})), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to update bookmark: {str(e)}')), 500


@recommendations_bp.route('/bookmarked', methods=['GET'])
def get_bookmarked_recommendations():
    """Get all bookmarked career recommendations for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        recommendations = execute_query(
            """SELECT cr.*, cp.career_name, cp.career_description, cp.required_skills, cp.average_salary
            FROM career_recommendations cr
            JOIN career_paths cp ON cr.career_path_id = cp.career_path_id
            WHERE cr.user_id = %s AND cr.is_bookmarked = 1 ORDER BY cr.match_score DESC""",
            (user_id,),
            dictionary=True
        )
        
        return jsonify(format_response(True, 'Bookmarked recommendations retrieved successfully', recommendations)), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to retrieve bookmarked recommendations: {str(e)}')), 500
