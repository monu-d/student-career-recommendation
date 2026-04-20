"""
Coding Assessment Routes
Handles code analysis using AI API with deterministic fallback
"""

from flask import Blueprint, request, jsonify, g
from functools import wraps
import json
import re
import random
from database import execute_query, execute_insert, execute_update
import jwt
from datetime import datetime
import os
from openai import OpenAI

coding_assessment_bp = Blueprint('coding_assessment', __name__)

# Initialize OpenRouter/OpenAI client for code analysis
openrouter_api_key = os.getenv('OPENROUTER_API_KEY')
if not openrouter_api_key:
    print("WARNING: OPENROUTER_API_KEY not found in environment variables")
    client = None
else:
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=openrouter_api_key
    )

def token_required(f):
    """Decorator to verify JWT token"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'success': False, 'message': 'Token is missing'}), 401
        print(f"Token received: {token}")
        try:
            if token.startswith('Bearer '):
                token = token[7:]
            data = jwt.decode(token, 'pengypath_secret_key_2024_secure_token_generation', algorithms=['HS256'])
            print(f"Decoded token data: {data}")
            g.user_id = data['user_id']
        except Exception as e:
            print(f"Error decoding token: {e}")
            return jsonify({'success': False, 'message': f'Token is invalid: {str(e)}'}), 401
        return f(*args, **kwargs)
    return decorated


@coding_assessment_bp.route('/api/coding/current-question', methods=['GET'])
@token_required
def get_current_question():
    """Get 1 random question for the user from 50 available questions"""
    try:
        user_id = g.user_id

        # Fetch 1 random question from the 50 available
        random_question_query = """
        SELECT id, question_text, difficulty, category
        FROM coding_questions
        ORDER BY RAND()
        LIMIT 1
        """
        random_questions = execute_query(random_question_query, dictionary=True)

        if not random_questions:
            return jsonify({'success': False, 'message': 'No questions available'}), 404

        # Store the assigned question for this user
        question = random_questions[0]
        
        # First, remove any existing question assignment
        execute_update(
            "DELETE FROM user_current_question WHERE user_id = %s",
            (user_id,)
        )
        
        # Insert the new question assignment
        execute_update(
            """INSERT INTO user_current_question (user_id, question_id, assigned_at)
            VALUES (%s, %s, NOW())""",
            (user_id, question['id'])
        )

        return jsonify({
            'success': True,
            'data': question
        }), 200

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500




@coding_assessment_bp.route('/api/coding/submit', methods=['POST'])
@token_required
def submit_coding_question():
    """Submit code for AI analysis"""
    try:
        user_id = g.user_id
        data = request.get_json()

        code = data.get('code')
        language = data.get('language', 'python')
        question_text = data.get('question_text', 'Write a program')

        if not code:
            return jsonify({'success': False, 'message': 'Code is required'}), 400

        # Analyze the code using LOCAL execution and static analysis
        analysis = analyze_code_with_ai(code, language, question_text)

        # Save assessment scores to database
        save_assessment_scores(user_id, analysis, code, language, question_text)

        # Assign a new question for next session
        all_questions_query = "SELECT id, question_text, difficulty FROM coding_questions"
        all_questions = execute_query(all_questions_query, dictionary=True)

        selected = random.choice(all_questions)

        # Update the assigned question
        update_query = """
        UPDATE user_current_question 
        SET question_id = %s, assigned_at = CURRENT_TIMESTAMP
        WHERE user_id = %s
        """
        execute_update(update_query, (selected['id'], user_id))

        # Format response to match frontend expectations
        response_data = {
            'score': analysis['score'],
            'feedback': {
                'correctness': analysis['correctness'],
                'efficiency': analysis['efficiency'],
                'style': analysis['style'],
                'errors': analysis['errors'],
                'warnings': analysis['warnings'],
                'suggestions': analysis['suggestions']
            }
        }

        return jsonify({
            'success': True,
            'data': response_data
        }), 200

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


def analyze_code_with_ai(code, language, question_text):
    """Analyze submitted code using AI API first, then deterministic fallback if it fails"""
    
    print(f"Analyzing code for language: {language}")
    
    # Try AI analysis first if API key is available
    if client:
        try:
            ai_analysis = analyze_code_with_api(code, language, question_text)
            if ai_analysis:
                print(f"AI Analysis successful: Score={ai_analysis['score']}")
                return ai_analysis
        except Exception as e:
            print(f"AI Analysis failed: {e}, using estimated fallback")
    else:
        print("No API client available, using estimated fallback")
    
    # Estimated fallback analysis (deterministic but marked as estimated)
    analysis = deterministic_code_analysis(code, language, question_text)
    analysis['is_estimated'] = True
    analysis['warnings'].insert(0, "AI analysis unavailable - showing estimated score based on code structure")
    return analysis


def analyze_code_with_api(code, language, question_text):
    """Analyze code using AI API (OpenRouter)"""
    
    prompt = f"""Analyze the following {language} code submitted for this question: "{question_text}"

Code:
```{language}
{code}
```

Provide a detailed analysis with these exact metrics:
1. **Correctness** (0-100): Does the code solve the problem correctly? Consider logic errors, edge cases, and correctness of the solution.
2. **Efficiency** (0-100): Analyze time/space complexity, algorithmic efficiency, and performance.
3. **Style** (0-100): Evaluate code readability, naming conventions, comments, formatting, and best practices.
4. **Overall Score** (0-100): Weighted average based on the above.

Also provide:
- **Errors**: List any syntax or logic errors found
- **Warnings**: List potential issues or improvements
- **Suggestions**: List actionable suggestions to improve the code

Return ONLY valid JSON in this exact format:
{{
    "score": 85,
    "correctness": 90,
    "efficiency": 80,
    "style": 85,
    "errors": [],
    "warnings": ["Consider adding input validation"],
    "suggestions": ["Use list comprehension for better readability"]
}}

If there are errors, include them in the errors array. Scores should reflect actual code quality."""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,  # Low temperature for more consistent results
        max_tokens=800
    )
    
    result = response.choices[0].message.content
    
    # Parse JSON response
    def extract_json(text):
        try:
            text = text.strip()
            if text.startswith("```"):
                text = text.split("```")[1]
                if text.startswith("json"):
                    text = text[4:]
            text = text.strip()
            return json.loads(text)
        except:
            return None
    
    parsed = extract_json(result)
    if parsed and 'score' in parsed:
        return {
            'score': int(parsed.get('score', 0)),
            'correctness': int(parsed.get('correctness', 0)),
            'efficiency': int(parsed.get('efficiency', 0)),
            'style': int(parsed.get('style', 0)),
            'errors': parsed.get('errors', []),
            'warnings': parsed.get('warnings', []),
            'suggestions': parsed.get('suggestions', [])
        }
    return None


def deterministic_code_analysis(code, language, question_text):
    """Deterministic code analysis fallback (no randomness) based on actual code quality"""
    
    print(f"Running deterministic analysis for {language}")
    
    analysis = {
        'score': 0,
        'correctness': 0,
        'efficiency': 0,
        'style': 0,
        'errors': [],
        'warnings': [],
        'suggestions': [],
        'is_estimated': False
    }
    
    # 1. SYNTAX CHECK (Deterministic)
    if language.lower() == 'python':
        try:
            compile(code, '<string>', 'exec')
            analysis['correctness'] = 80  # Base for valid syntax
        except SyntaxError as e:
            analysis['errors'].append(f"Syntax Error on line {e.lineno}: {e.msg}")
            analysis['correctness'] = 20
            analysis['score'] = 25
            analysis['style'] = 30
            analysis['efficiency'] = 20
            analysis['suggestions'].insert(0, "Fix syntax errors first before improving code quality.")
            return analysis
        except Exception as e:
            analysis['errors'].append(f"Compilation Error: {str(e)}")
            analysis['correctness'] = 30
            analysis['score'] = 35
            analysis['style'] = 40
            analysis['efficiency'] = 30
            return analysis
    
    # 2. CODE EXECUTION TEST (Deterministic)
    try:
        exec_globals = {
            '__builtins__': {
                'print': lambda *args, **kwargs: None,
                'len': len, 'range': range, 'int': int, 'str': str,
                'list': list, 'dict': dict, 'set': set, 'tuple': tuple,
                'sum': sum, 'max': max, 'min': min, 'abs': abs,
                'pow': pow, 'round': round, 'sorted': sorted,
                'enumerate': enumerate, 'zip': zip, 'map': map,
                'filter': filter, 'any': any, 'all': all,
                'type': type, 'isinstance': isinstance,
                'True': True, 'False': False, 'None': None,
            }
        }
        exec_locals = {}
        exec(code, exec_globals, exec_locals)
        analysis['correctness'] = 90  # Code executes
        analysis['errors'] = []
    except Exception as e:
        analysis['errors'].append(f"Runtime Error: {str(e)}")
        analysis['correctness'] = 50
        analysis['warnings'].append("Code has valid syntax but failed during execution")
    
    # 3. STYLE ANALYSIS (Deterministic rules)
    lines = code.strip().split('\n')
    non_empty_lines = [l for l in lines if l.strip()]
    style_score = 70  # Base score
    
    # Indentation check (4 spaces)
    indent_issues = []
    for i, line in enumerate(lines, 1):
        if line.strip() and not line.strip().startswith('#'):
            leading_spaces = len(line) - len(line.lstrip())
            if leading_spaces > 0 and leading_spaces % 4 != 0:
                indent_issues.append(f"Line {i}: Indentation not multiple of 4")
    
    if not indent_issues:
        style_score += 10
    else:
        analysis['warnings'].extend(indent_issues[:3])
        style_score -= 5
    
    # Comments check
    has_comments = any(line.strip().startswith('#') for line in lines)
    if has_comments:
        style_score += 10
    else:
        analysis['suggestions'].append("Add comments to explain your code logic.")
    
    # Variable naming check
    single_char_vars = re.findall(r'\b([a-zA-Z])\b', code)
    if len(single_char_vars) > 3:
        style_score -= 10
        analysis['warnings'].append("Use descriptive variable names instead of single letters.")
    
    # Line length check
    long_lines = [i for i, line in enumerate(lines, 1) if len(line) > 79]
    if long_lines:
        style_score -= 5
        analysis['warnings'].append(f"Lines {long_lines[:2]} exceed 79 characters.")
    
    analysis['style'] = max(0, min(100, style_score))
    
    # 4. EFFICIENCY ANALYSIS (Deterministic rules)
    efficiency_score = 75  # Base score
    
    # Check for inefficient patterns
    if 'for' in code and 'range(len(' in code:
        efficiency_score -= 10
        analysis['suggestions'].append("Use 'enumerate()' instead of 'range(len())'.")
    
    # Check for list comprehensions (efficient)
    if re.search(r'\[.*for.*in.*\]', code):
        efficiency_score += 5
    
    # Check for nested loops
    loop_count = code.count('for ') + code.count('while ')
    if loop_count > 2:
        efficiency_score -= 5
        analysis['suggestions'].append("Multiple loops detected - verify if all are necessary.")
    
    # Code length checks
    if len(non_empty_lines) < 3:
        efficiency_score -= 10
        analysis['suggestions'].append("Code seems short - ensure all requirements are handled.")
    elif len(non_empty_lines) > 50:
        efficiency_score -= 5
        analysis['suggestions'].append("Consider breaking code into smaller functions.")
    
    analysis['efficiency'] = max(0, min(100, efficiency_score))
    
    # 5. FINAL SCORE CALCULATION (Deterministic weighted formula)
    if analysis['errors']:
        analysis['score'] = int(
            analysis['correctness'] * 0.5 + 
            analysis['style'] * 0.3 + 
            analysis['efficiency'] * 0.2
        )
    else:
        analysis['score'] = int(
            analysis['correctness'] * 0.4 + 
            analysis['style'] * 0.3 + 
            analysis['efficiency'] * 0.3
        )
    
    # 6. FEEDBACK MESSAGES (Based on score ranges)
    if analysis['score'] >= 90:
        analysis['suggestions'].insert(0, "Excellent code! Very well written and efficient.")
    elif analysis['score'] >= 70:
        analysis['suggestions'].insert(0, "Good code! Minor improvements can make it even better.")
    elif analysis['score'] >= 50:
        analysis['suggestions'].insert(0, "Fair attempt. Review the suggestions above to improve.")
    else:
        analysis['suggestions'].insert(0, "Keep practicing! Focus on fixing errors first.")
    
    print(f"Deterministic Analysis: Score={analysis['score']}, Correctness={analysis['correctness']}, Style={analysis['style']}, Efficiency={analysis['efficiency']}")
    return analysis


def save_assessment_scores(user_id, analysis, code, language, question_text):
    """Save coding assessment scores to database"""
    try:
        # Convert lists to JSON strings
        errors_json = json.dumps(analysis.get('errors', [])) if analysis.get('errors') else None
        warnings_json = json.dumps(analysis.get('warnings', [])) if analysis.get('warnings') else None
        suggestions_json = json.dumps(analysis.get('suggestions', [])) if analysis.get('suggestions') else None
        
        # Check if user already has scores (update if exists)
        existing = execute_query(
            "SELECT id FROM coding_assessment_scores WHERE user_id = %s",
            (user_id,),
            dictionary=True
        )
        
        if existing:
            # Update existing record
            execute_update(
                """UPDATE coding_assessment_scores 
                SET overall_score = %s, correctness_score = %s, efficiency_score = %s, 
                    style_score = %s, errors = %s, warnings = %s, suggestions = %s,
                    submitted_code = %s, question_text = %s, language = %s,
                    updated_at = CURRENT_TIMESTAMP
                WHERE user_id = %s""",
                (
                    analysis.get('score', 0),
                    analysis.get('correctness', 0),
                    analysis.get('efficiency', 0),
                    analysis.get('style', 0),
                    errors_json,
                    warnings_json,
                    suggestions_json,
                    code,
                    question_text,
                    language,
                    user_id
                )
            )
        else:
            # Insert new record
            execute_insert(
                """INSERT INTO coding_assessment_scores 
                (user_id, overall_score, correctness_score, efficiency_score, style_score, 
                 errors, warnings, suggestions, submitted_code, question_text, language)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                (
                    user_id,
                    analysis.get('score', 0),
                    analysis.get('correctness', 0),
                    analysis.get('efficiency', 0),
                    analysis.get('style', 0),
                    errors_json,
                    warnings_json,
                    suggestions_json,
                    code,
                    question_text,
                    language
                )
            )
        print(f"✓ Saved assessment scores for user {user_id}")
    except Exception as e:
        print(f"❌ Failed to save assessment scores: {e}")


def fallback_analysis(code, language):
    """Fallback analysis if AI fails - uses deterministic analysis"""
    return deterministic_code_analysis(code, language, "General question")
