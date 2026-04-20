"""
Roadmap routes for PENGYPATH backend
Handles career roadmap and milestone management
"""
from flask import Blueprint, request, jsonify
from database import execute_query, execute_insert, execute_update
from utils import format_response, decode_token
from config import Config
import json
import os
from openai import OpenAI

roadmap_bp = Blueprint('roadmap', __name__, url_prefix='/api/roadmap')

# Initialize APIFreeLLM API for career roadmap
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


def generate_fallback_roadmap(career_name):
    """Generate random fallback roadmap when AI is unavailable"""
    import random
    
    # All possible phases for random selection
    all_phases = [
        {
            "phase_name": "Foundations",
            "duration": "2-3 months",
            "topics": [
                "Mathematics & Logic: Discrete math, algorithms, data structures",
                "Computer Science Basics: Operating systems, networking, databases",
                "Version Control: Git/GitHub for collaboration"
            ]
        },
        {
            "phase_name": "Programming Languages",
            "duration": "3-4 months",
            "topics": [
                "Core Languages: Python, Java, C++ (choose at least one)",
                "Web Development: JavaScript, TypeScript, Node.js",
                "Specialization Languages: Go, Rust, Kotlin, Swift depending on career goals"
            ]
        },
        {
            "phase_name": "Frontend Development",
            "duration": "2-3 months",
            "topics": [
                "HTML, CSS, JavaScript fundamentals",
                "Frameworks: React, Angular, Vue",
                "Responsive design and accessibility"
            ]
        },
        {
            "phase_name": "Backend Development",
            "duration": "3-4 months",
            "topics": [
                "Databases: MySQL, PostgreSQL, MongoDB",
                "Frameworks: Spring Boot (Java), Django/Flask (Python), Express.js (Node)",
                "API Design: REST, GraphQL"
            ]
        },
        {
            "phase_name": "Full-Stack & System Design",
            "duration": "2-3 months",
            "topics": [
                "Combine frontend + backend skills",
                "Learn system design principles: scalability, caching, load balancing",
                "Practice with mock interviews and design problems"
            ]
        },
        {
            "phase_name": "DevOps & Cloud",
            "duration": "2-3 months",
            "topics": [
                "CI/CD pipelines",
                "Cloud Platforms: AWS, Azure, GCP",
                "Containerization: Docker, Kubernetes"
            ]
        },
        {
            "phase_name": "AI & Machine Learning",
            "duration": "3-4 months",
            "topics": [
                "Python for AI: NumPy, Pandas, Matplotlib",
                "Machine Learning: TensorFlow, PyTorch, Scikit-learn",
                "Deep Learning: Neural networks, CNNs, RNNs"
            ]
        },
        {
            "phase_name": "Cybersecurity",
            "duration": "2-3 months",
            "topics": [
                "Security Fundamentals: Encryption, authentication, authorization",
                "Ethical Hacking: Penetration testing, vulnerability assessment",
                "Security Tools: Wireshark, Metasploit, Burp Suite"
            ]
        },
        {
            "phase_name": "Mobile Development",
            "duration": "3-4 months",
            "topics": [
                "Android Development: Java/Kotlin, Android Studio",
                "iOS Development: Swift, Xcode",
                "Cross-Platform: React Native, Flutter"
            ]
        },
        {
            "phase_name": "Data Science",
            "duration": "3-4 months",
            "topics": [
                "Data Analysis: SQL, Excel, Python libraries",
                "Data Visualization: Tableau, Power BI, D3.js",
                "Big Data: Hadoop, Spark, Kafka"
            ]
        },
        {
            "phase_name": "Projects & Portfolio",
            "duration": "2-3 months",
            "topics": [
                "Build real-world projects (web apps, APIs, mobile apps)",
                "Contribute to open-source",
                "Showcase on GitHub and LinkedIn"
            ]
        },
        {
            "phase_name": "Interview Preparation",
            "duration": "1-2 months",
            "topics": [
                "DSA practice: LeetCode, HackerRank",
                "System design interviews",
                "Behavioral and HR rounds"
            ]
        }
    ]
    
    # Randomly select 5-7 phases
    num_phases = random.randint(5, 7)
    selected_phases = random.sample(all_phases, num_phases)
    
    # Add phase numbers and random note
    for i, phase in enumerate(selected_phases, 1):
        phase["phase_number"] = i
        phase["topics"] = [topic + " (Randomly selected - AI analysis unavailable)" for topic in phase["topics"]]
    
    return {
        "career": career_name,
        "phases": selected_phases
    }


@roadmap_bp.route('/generate', methods=['POST'])
def generate_roadmap():
    """Generate a career roadmap for authenticated user based on their recommended career path"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        data = request.get_json() or {}
        career_path_id = data.get('career_path_id')
        selected_career = data.get('selected_career')
        if not career_path_id and selected_career:
            path = execute_query(
                "SELECT career_path_id FROM career_paths WHERE LOWER(career_name)=LOWER(%s) LIMIT 1",
                (selected_career,),
                dictionary=True
            )
            if not path:
                path = execute_query(
                    "SELECT career_path_id FROM career_paths WHERE LOWER(career_name) LIKE LOWER(%s) LIMIT 1",
                    (f"%{selected_career}%",),
                    dictionary=True
                )
            if not path:
                path = execute_query(
                    "SELECT career_path_id FROM career_paths WHERE LOWER(%s) LIKE CONCAT('%%', LOWER(career_name), '%%') LIMIT 1",
                    (selected_career,),
                    dictionary=True
                )
            if not path:
                path = execute_query(
                    """SELECT career_path_id FROM career_recommendations
                       WHERE user_id = %s ORDER BY match_score DESC LIMIT 1""",
                    (user_id,),
                    dictionary=True
                )
            if path:
                career_path_id = path[0]['career_path_id']
        
        if not career_path_id:
            return jsonify(format_response(False, 'Career path ID is required')), 400
        
        # Get career path details
        career_path = execute_query(
            "SELECT * FROM career_paths WHERE career_path_id = %s",
            (career_path_id,),
            dictionary=True
        )
        
        if not career_path:
            return jsonify(format_response(False, 'Career path not found')), 404
        
        # Generate roadmap phases using OpenRouter API
        prompt = f"""
Generate a comprehensive, detailed career roadmap as strict JSON only.
Career: {career_path[0]['career_name']}

The roadmap should be similar to this structure (example for Software Engineer):
1. Foundations
   Mathematics & Logic: Discrete math, algorithms, data structures
   Computer Science Basics: Operating systems, networking, databases
   Version Control: Git/GitHub for collaboration
2. Programming Languages
   Core Languages: Python, Java, C++ (choose at least one)
   Web Development: JavaScript, TypeScript, Node.js
   Specialization Languages: Go, Rust, Kotlin, Swift depending on career goals
3. Frontend Development
   HTML, CSS, JavaScript
   Frameworks: React, Angular, Vue
   Responsive design and accessibility
4. Backend Development
   Databases: MySQL, PostgreSQL, MongoDB
   Frameworks: Spring Boot (Java), Django/Flask (Python), Express.js (Node)
   API Design: REST, GraphQL
5. Full-Stack & System Design
   Combine frontend + backend skills
   Learn system design principles: scalability, caching, load balancing
   Practice with mock interviews and design problems
6. DevOps & Cloud
   CI/CD pipelines
   Cloud Platforms: AWS, Azure, GCP
   Containerization: Docker, Kubernetes
7. Specializations
   AI/ML Engineer: Python, TensorFlow, PyTorch
   Cybersecurity: Encryption, secure coding, penetration testing
   Mobile Development: Android (Java/Kotlin), iOS (Swift)
8. Projects & Portfolio
   Build real-world projects (web apps, APIs, mobile apps)
   Contribute to open-source
   Showcase on GitHub and LinkedIn
9. Interview Preparation
   DSA practice: LeetCode, HackerRank
   System design interviews
   Behavioral and HR rounds

Return ONLY strict JSON with this exact structure:
{{
  "career": "...",
  "phases": [
    {{
      "phase_number": 1,
      "phase_name": "Foundations",
      "duration": "2-3 months",
      "topics": [
        "Mathematics & Logic: Discrete math, algorithms, data structures",
        "Computer Science Basics: Operating systems, networking, databases",
        "Version Control: Git/GitHub for collaboration"
      ]
    }},
    {{
      "phase_number": 2,
      "phase_name": "Programming Languages",
      "duration": "3-4 months",
      "topics": [
        "Core Languages: Python, Java, C++ (choose at least one)",
        "Web Development: JavaScript, TypeScript, Node.js",
        "Specialization Languages: Go, Rust, Kotlin, Swift depending on career goals"
      ]
    }}
  ]
}}

Generate 8-10 phases with detailed topics for each phase. Each phase should have:
- phase_number (1, 2, 3, etc.)
- phase_name (clear, descriptive name)
- duration (estimated time to complete)
- topics (array of 3-5 specific, actionable topics with brief descriptions)

Make the roadmap specific to {career_path[0]['career_name']} with relevant, practical topics.
"""
        
        try:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1400
            )
            result = response.choices[0].message.content
            result = result.strip()
            if result.startswith("```"):
                result = result.split("```")[1]
                if result.startswith("json"):
                    result = result[4:]
            result = result.strip()
            text = result
            roadmap_data = json.loads(text[text.find('{'):text.rfind('}')+1]) if "{" in text and "}" in text else generate_fallback_roadmap(career_path[0]['career_name'])
        except Exception as e:
            print(f"OpenRouter API error: {e}")
            roadmap_data = generate_fallback_roadmap(career_path[0]['career_name'])

        # Save milestones (skip duplicates)
        order_no = 1
        for phase in roadmap_data.get("phases", []):
            for milestone in phase.get("milestones", []):
                existing_milestone = execute_query(
                    """SELECT milestone_id FROM roadmap_milestones WHERE career_path_id=%s AND milestone_name=%s LIMIT 1""",
                    (career_path_id, milestone),
                    dictionary=True
                )
                if not existing_milestone:
                    execute_insert(
                        """INSERT INTO roadmap_milestones (career_path_id, milestone_name, milestone_description, milestone_order)
                           VALUES (%s, %s, %s, %s)""",
                        (career_path_id, milestone, f"{phase.get('phase_name', '')} ({phase.get('duration', '')})", order_no)
                    )
                order_no += 1

        milestones = execute_query(
            """SELECT * FROM roadmap_milestones 
            WHERE career_path_id = %s ORDER BY milestone_order""",
            (career_path_id,),
            dictionary=True
        )
        
        # Create user roadmap progress entries
        for milestone in milestones:
            existing = execute_query(
                """SELECT progress_id FROM user_roadmap_progress 
                WHERE user_id = %s AND milestone_id = %s""",
                (user_id, milestone['milestone_id'])
            )
            
            if not existing:
                execute_insert(
                    """INSERT INTO user_roadmap_progress (user_id, milestone_id, status)
                    VALUES (%s, %s, 'not_started')""",
                    (user_id, milestone['milestone_id'])
                )
        
        return jsonify(format_response(True, 'Career roadmap generated successfully', {
            'roadmap': roadmap_data,
            'milestones': milestones
        })), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to generate roadmap: {str(e)}')), 500


@roadmap_bp.route('/milestones', methods=['GET'])
def get_roadmap_milestones():
    """Get roadmap milestones for authenticated user's chosen career path"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        # Get user's latest career recommendation
        recommendation = execute_query(
            """SELECT cr.career_path_id FROM career_recommendations cr
            JOIN career_paths cp ON cr.career_path_id = cp.career_path_id
            WHERE cr.user_id = %s ORDER BY cr.match_score DESC LIMIT 1""",
            (user_id,),
            dictionary=True
        )
        
        if not recommendation:
            return jsonify(format_response(False, 'No career recommendation found. Please generate recommendations first.')), 404
        
        career_path_id = recommendation[0]['career_path_id']
        
        # Get milestones with user progress
        milestones = execute_query(
            """SELECT rm.*, urp.status, urp.completed_at
            FROM roadmap_milestones rm
            LEFT JOIN user_roadmap_progress urp ON rm.milestone_id = urp.milestone_id AND urp.user_id = %s
            WHERE rm.career_path_id = %s ORDER BY rm.milestone_order""",
            (user_id, career_path_id),
            dictionary=True
        )
        
        return jsonify(format_response(True, 'Roadmap milestones retrieved successfully', milestones)), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to retrieve roadmap milestones: {str(e)}')), 500


@roadmap_bp.route('/milestone/<int:milestone_id>/complete', methods=['POST'])
def complete_milestone(milestone_id):
    """Mark a milestone as completed"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        # Update milestone status
        affected_rows = execute_update(
            """UPDATE user_roadmap_progress 
            SET status = 'completed', completed_at = NOW()
            WHERE user_id = %s AND milestone_id = %s""",
            (user_id, milestone_id)
        )
        
        if affected_rows > 0:
            return jsonify(format_response(True, 'Milestone marked as completed')), 200
        else:
            return jsonify(format_response(False, 'Milestone not found or already completed')), 404
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to complete milestone: {str(e)}')), 500


@roadmap_bp.route('/milestone/<int:milestone_id>/start', methods=['POST'])
def start_milestone(milestone_id):
    """Mark a milestone as in progress"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        # Update milestone status
        affected_rows = execute_update(
            """UPDATE user_roadmap_progress 
            SET status = 'in_progress'
            WHERE user_id = %s AND milestone_id = %s""",
            (user_id, milestone_id)
        )
        
        if affected_rows > 0:
            return jsonify(format_response(True, 'Milestone marked as in progress')), 200
        else:
            return jsonify(format_response(False, 'Milestone not found')), 404
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to start milestone: {str(e)}')), 500


@roadmap_bp.route('/progress', methods=['GET'])
def get_roadmap_progress():
    """Get overall roadmap progress for authenticated user"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_id = get_user_from_token(token)
        
        if not user_id:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        # Get progress summary
        progress = execute_query(
            """SELECT 
                COUNT(*) as total_milestones,
                SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END) as completed,
                SUM(CASE WHEN status = 'in_progress' THEN 1 ELSE 0 END) as in_progress,
                SUM(CASE WHEN status = 'not_started' THEN 1 ELSE 0 END) as not_started
            FROM user_roadmap_progress WHERE user_id = %s""",
            (user_id,),
            dictionary=True
        )
        
        if progress:
            total = progress[0]['total_milestones']
            completed = progress[0]['completed']
            percentage = (completed / total * 100) if total > 0 else 0
            progress[0]['completion_percentage'] = round(percentage, 2)
        
        return jsonify(format_response(True, 'Roadmap progress retrieved successfully', progress[0] if progress else {})), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to retrieve roadmap progress: {str(e)}')), 500


@roadmap_bp.route('/all-paths', methods=['GET'])
def get_all_career_paths():
    """Get all available career paths with their milestones"""
    try:
        career_paths = execute_query(
            """SELECT * FROM career_paths ORDER BY career_name""",
            dictionary=True
        )
        
        # Get milestones for each career path
        for path in career_paths:
            milestones = execute_query(
                """SELECT * FROM roadmap_milestones 
                WHERE career_path_id = %s ORDER BY milestone_order""",
                (path['career_path_id'],),
                dictionary=True
            )
            path['milestones'] = milestones
        
        return jsonify(format_response(True, 'Career paths retrieved successfully', career_paths)), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Failed to retrieve career paths: {str(e)}')), 500
