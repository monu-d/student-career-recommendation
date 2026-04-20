"""
Authentication routes for PENGYPATH backend
Handles user registration, login, and password reset
"""
from flask import Blueprint, request, jsonify
from database import execute_query, execute_insert, execute_update
from utils import hash_password, verify_password, generate_token, decode_token, generate_reset_token, format_response, validate_email
from email_service import send_password_reset_email, send_welcome_email, send_otp_email
from datetime import datetime, timedelta
import random

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

# Temporary in-memory store for OTPs generated during registration
# Structure: { email: {"otp_code": str, "expires_at": datetime, "verified": bool} }
pending_otps = {}


@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['username', 'firstname', 'lastname', 'email', 'phone', 'password']
        for field in required_fields:
            if not data.get(field):
                return jsonify(format_response(False, f'{field} is required')), 400
        
        # Validate email format
        if not validate_email(data['email']):
            return jsonify(format_response(False, 'Invalid email format')), 400
        
        # Check if username already exists
        existing_user = execute_query(
            "SELECT user_id FROM users WHERE username = %s",
            (data['username'],)
        )
        if existing_user:
            return jsonify(format_response(False, 'Username already taken')), 400
        
        # Check if email already exists
        existing_email = execute_query(
            "SELECT user_id FROM users WHERE email = %s",
            (data['email'],)
        )
        if existing_email:
            return jsonify(format_response(False, 'Email already registered')), 400

        # Require OTP verification for new email
        otp_entry = pending_otps.get(data['email'])
        if not otp_entry or not otp_entry.get('verified'):
            return jsonify(format_response(False, 'Please verify the OTP sent to your email before registering')), 400
        
        # Hash password
        password_hash = hash_password(data['password'])
        
        # Insert new user
        user_id = execute_insert(
            """INSERT INTO users (username, firstname, lastname, email, phone, password_hash)
            VALUES (%s, %s, %s, %s, %s, %s)""",
            (data['username'], data['firstname'], data['lastname'], data['email'], data['phone'], password_hash)
        )
        
        # Create empty student profile
        execute_insert(
            """INSERT INTO student_profiles (user_id, full_name, email, phone)
            VALUES (%s, %s, %s, %s)""",
            (user_id, f"{data['firstname']} {data['lastname']}", data['email'], data['phone'])
        )
        
        # Send welcome email
        send_welcome_email(data['email'], data['username'])

        # Clear OTP cache for this email
        pending_otps.pop(data['email'], None)
        
        return jsonify(format_response(True, 'User registered successfully', {'user_id': user_id})), 201
        
    except Exception as e:
        return jsonify(format_response(False, f'Registration failed: {str(e)}')), 500


@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user and return JWT token"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data.get('login_identifier') or not data.get('password'):
            return jsonify(format_response(False, 'Login identifier and password are required')), 400
        
        login_identifier = data['login_identifier']
        password = data['password']
        
        # Check if login identifier is username or email
        user = execute_query(
            "SELECT * FROM users WHERE username = %s OR email = %s",
            (login_identifier, login_identifier),
            dictionary=True
        )
        
        if not user:
            return jsonify(format_response(False, 'Invalid credentials')), 401
        
        user = user[0]
        
        # Verify password
        if not verify_password(password, user['password_hash']):
            return jsonify(format_response(False, 'Invalid credentials')), 401
        
        # Generate JWT token
        token = generate_token(user['user_id'], user['email'])
        
        return jsonify(format_response(True, 'Login successful', {
            'token': token,
            'user': {
                'user_id': user['user_id'],
                'username': user['username'],
                'firstname': user['firstname'],
                'lastname': user['lastname'],
                'email': user['email']
            }
        })), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Login failed: {str(e)}')), 500


@auth_bp.route('/forgot-password', methods=['POST'])
def forgot_password():
    """Initiate password reset process"""
    try:
        data = request.get_json()
        email = data.get('email')
        
        if not email:
            return jsonify(format_response(False, 'Email is required')), 400
        
        # Check if email exists (don't reveal if it doesn't exist for security)
        user = execute_query(
            "SELECT user_id, email FROM users WHERE email = %s",
            (email,),
            dictionary=True
        )
        
        if user:
            user = user[0]
            
            # Generate reset token
            reset_token = generate_reset_token()
            expires_at = datetime.now() + timedelta(hours=1)
            
            # Store reset token
            execute_insert(
                """INSERT INTO password_reset_tokens (user_id, email, token, expires_at)
                VALUES (%s, %s, %s, %s)""",
                (user['user_id'], user['email'], reset_token, expires_at)
            )
            
            # Send password reset email
            reset_link = f"http://localhost:5000/reset-password.html?token={reset_token}"
            # Get username for email
            user_info = execute_query(
                "SELECT username FROM users WHERE user_id = %s",
                (user['user_id'],),
                dictionary=True
            )
            username = user_info[0]['username'] if user_info else 'User'
            send_password_reset_email(email, reset_link, username)
            
            return jsonify(format_response(True, 'Password reset link sent to your email')), 200
        
        # Return success even if email doesn't exist (security measure)
        return jsonify(format_response(True, 'If the email exists, a reset link will be sent')), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Password reset failed: {str(e)}')), 500


@auth_bp.route('/reset-password', methods=['POST'])
def reset_password():
    """Reset password using token"""
    try:
        data = request.get_json()
        token = data.get('token')
        new_password = data.get('new_password')
        
        if not token or not new_password:
            return jsonify(format_response(False, 'Token and new password are required')), 400
        
        # Validate token
        reset_token = execute_query(
            """SELECT * FROM password_reset_tokens 
            WHERE token = %s AND expires_at > NOW() AND used = FALSE""",
            (token,),
            dictionary=True
        )
        
        if not reset_token:
            return jsonify(format_response(False, 'Invalid or expired token')), 400
        
        reset_token = reset_token[0]
        
        # Hash new password
        password_hash = hash_password(new_password)
        
        # Update user password
        execute_update(
            "UPDATE users SET password_hash = %s WHERE user_id = %s",
            (password_hash, reset_token['user_id'])
        )
        
        # Mark token as used
        execute_update(
            "UPDATE password_reset_tokens SET used = TRUE WHERE token_id = %s",
            (reset_token['token_id'],)
        )
        
        return jsonify(format_response(True, 'Password reset successful')), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Password reset failed: {str(e)}')), 500


@auth_bp.route('/verify-token', methods=['POST'])
def verify_token():
    """Verify JWT token and return user info"""
    try:
        data = request.get_json()
        token = data.get('token')
        
        if not token:
            return jsonify(format_response(False, 'Token is required')), 400
        
        payload = decode_token(token)
        
        if not payload:
            return jsonify(format_response(False, 'Invalid or expired token')), 401
        
        # Get user info
        user = execute_query(
            "SELECT user_id, username, firstname, lastname, email FROM users WHERE user_id = %s",
            (payload['user_id'],),
            dictionary=True
        )
        
        if not user:
            return jsonify(format_response(False, 'User not found')), 404
        
        return jsonify(format_response(True, 'Token valid', {'user': user[0]})), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'Token verification failed: {str(e)}')), 500


@auth_bp.route('/send-otp', methods=['POST'])
def send_otp():
    """Send OTP for email verification"""
    try:
        data = request.get_json()
        email = data.get('email')
        
        if not email:
            return jsonify(format_response(False, 'Email is required')), 400
        
        # Validate email format
        if not validate_email(email):
            return jsonify(format_response(False, 'Invalid email format')), 400
        
        # If email already exists, block sending OTP
        existing = execute_query(
            "SELECT user_id FROM users WHERE email = %s",
            (email,),
            dictionary=True
        )
        
        if existing:
            return jsonify(format_response(False, 'Account already exists')), 409
        
        # Generate 6-digit OTP
        otp_code = ''.join([str(random.randint(0, 9)) for _ in range(6)])
        expires_at = datetime.now() + timedelta(minutes=10)
        
        # Store OTP in memory for registration flow
        pending_otps[email] = {
            'otp_code': otp_code,
            'expires_at': expires_at,
            'verified': False
        }
        
        # Send OTP email
        email_sent = send_otp_email(email, otp_code, email.split('@')[0])
        
        if not email_sent:
            # Email failed to send, but OTP is stored in database
            # Log OTP to console for development/testing
            print(f"⚠️ Email sending failed. OTP for {email}: {otp_code}")
            print(f"⚠️ OTP expires at: {expires_at}")
        
        return jsonify(format_response(True, 'OTP sent successfully to your email')), 200
        
    except Exception as e:
        print(f"❌ send_otp error: {str(e)}")
        return jsonify(format_response(False, f'Failed to send OTP: {str(e)}')), 500


@auth_bp.route('/verify-otp', methods=['POST'])
def verify_otp():
    """Verify OTP code"""
    try:
        data = request.get_json()
        email = data.get('email')
        otp_code = data.get('otp_code')
        
        if not email or not otp_code:
            return jsonify(format_response(False, 'Email and OTP code are required')), 400
        
        # Get user by email
        user = execute_query(
            "SELECT user_id FROM users WHERE email = %s",
            (email,),
            dictionary=True
        )

        # Existing user flow (uses DB stored OTPs)
        if user:
            user = user[0]
            
            otp_record = execute_query(
                """SELECT * FROM otp_verifications 
                WHERE user_id = %s AND otp_code = %s AND expires_at > NOW() AND used = FALSE""",
                (user['user_id'], otp_code),
                dictionary=True
            )
            
            if not otp_record:
                return jsonify(format_response(False, 'Invalid or expired OTP')), 400
            
            execute_update(
                "UPDATE otp_verifications SET used = TRUE WHERE verification_id = %s",
                (otp_record[0]['verification_id'],)
            )
            
            execute_update(
                "UPDATE users SET is_email_verified = TRUE WHERE user_id = %s",
                (user['user_id'],)
            )
            
            return jsonify(format_response(True, 'OTP verified successfully')), 200

        # Registration flow (user not yet created) uses in-memory pending OTP
        otp_entry = pending_otps.get(email)
        if not otp_entry:
            return jsonify(format_response(False, 'No OTP requested for this email')), 404

        if otp_entry.get('verified'):
            return jsonify(format_response(True, 'OTP already verified')), 200

        if datetime.now() > otp_entry['expires_at']:
            pending_otps.pop(email, None)
            return jsonify(format_response(False, 'OTP expired. Please request a new one')), 400
        
        if otp_entry['otp_code'] != otp_code:
            return jsonify(format_response(False, 'Invalid OTP. Please retry')), 400

        otp_entry['verified'] = True

        return jsonify(format_response(True, 'OTP verified successfully. You can now complete registration')), 200
        
    except Exception as e:
        return jsonify(format_response(False, f'OTP verification failed: {str(e)}')), 500
