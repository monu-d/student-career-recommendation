"""
Email service module for PENGYPATH backend
Handles sending emails for OTP verification and password reset
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import Config


def send_email(to_email, subject, html_content):
    """
    Send an email using SMTP configuration
    
    Args:
        to_email: Recipient email address
        subject: Email subject
        html_content: HTML content of the email
    
    Returns:
        bool: True if email sent successfully, False otherwise
    """
    try:
        # Check if SMTP is configured
        if not Config.SMTP_EMAIL or not Config.SMTP_PASSWORD:
            print("⚠️ SMTP not configured. Email not sent.")
            print(f"📧 Email would be sent to: {to_email}")
            print(f"📧 Subject: {subject}")
            return False
        
        # Create message
        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = f"{Config.EMAIL_FROM_NAME} <{Config.EMAIL_FROM_ADDRESS}>"
        msg['To'] = to_email
        
        # Attach HTML content
        html_part = MIMEText(html_content, 'html')
        msg.attach(html_part)
        
        # Connect to SMTP server
        if Config.SMTP_USE_TLS:
            server = smtplib.SMTP(Config.SMTP_SERVER, Config.SMTP_PORT)
            server.starttls()
        else:
            server = smtplib.SMTP(Config.SMTP_SERVER, Config.SMTP_PORT)
        
        # Login and send
        server.login(Config.SMTP_EMAIL, Config.SMTP_PASSWORD)
        server.send_message(msg)
        server.quit()
        
        print(f"✅ Email sent successfully to {to_email}")
        return True
        
    except Exception as e:
        print(f"❌ Failed to send email: {str(e)}")
        print(f"📧 Email would be sent to: {to_email}")
        print(f"📧 Subject: {subject}")
        return False


def send_otp_email(to_email, otp_code, username):
    """
    Send OTP verification email
    
    Args:
        to_email: Recipient email address
        otp_code: OTP code to send
        username: Username of the user
    
    Returns:
        bool: True if email sent successfully, False otherwise
    """
    subject = "PENGYPATH - Verify Your Email Address"
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                font-family: Arial, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
            }}
            .container {{
                background-color: #f9f9f9;
                padding: 30px;
                border-radius: 10px;
                border: 1px solid #ddd;
            }}
            .header {{
                text-align: center;
                margin-bottom: 30px;
            }}
            .logo {{
                font-size: 24px;
                font-weight: bold;
                color: #3498db;
            }}
            .otp-box {{
                background-color: #3498db;
                color: white;
                padding: 20px;
                text-align: center;
                font-size: 32px;
                font-weight: bold;
                letter-spacing: 5px;
                border-radius: 5px;
                margin: 20px 0;
            }}
            .footer {{
                text-align: center;
                margin-top: 30px;
                font-size: 12px;
                color: #666;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <div class="logo">🎓 PENGYPATH</div>
                <h2>Email Verification</h2>
            </div>
            
            <p>Hi <strong>{username}</strong>,</p>
            
            <p>Thank you for registering with PENGYPATH! To complete your registration, please verify your email address using the OTP code below:</p>
            
            <div class="otp-box">{otp_code}</div>
            
            <p><strong>This OTP will expire in 10 minutes.</strong></p>
            
            <p>If you didn't request this verification, please ignore this email.</p>
            
            <div class="footer">
                <p>&copy; 2024 PENGYPATH. All rights reserved.</p>
                <p>This is an automated email. Please do not reply.</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    return send_email(to_email, subject, html_content)


def send_password_reset_email(to_email, reset_link, username):
    """
    Send password reset email
    
    Args:
        to_email: Recipient email address
        reset_link: Password reset link
        username: Username of the user
    
    Returns:
        bool: True if email sent successfully, False otherwise
    """
    subject = "PENGYPATH - Reset Your Password"
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                font-family: Arial, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
            }}
            .container {{
                background-color: #f9f9f9;
                padding: 30px;
                border-radius: 10px;
                border: 1px solid #ddd;
            }}
            .header {{
                text-align: center;
                margin-bottom: 30px;
            }}
            .logo {{
                font-size: 24px;
                font-weight: bold;
                color: #3498db;
            }}
            .button {{
                display: inline-block;
                background-color: #3498db;
                color: white;
                padding: 15px 30px;
                text-decoration: none;
                border-radius: 5px;
                font-size: 16px;
                margin: 20px 0;
            }}
            .button:hover {{
                background-color: #2980b9;
            }}
            .footer {{
                text-align: center;
                margin-top: 30px;
                font-size: 12px;
                color: #666;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <div class="logo">🎓 PENGYPATH</div>
                <h2>Password Reset Request</h2>
            </div>
            
            <p>Hi <strong>{username}</strong>,</p>
            
            <p>We received a request to reset your password for your PENGYPATH account. Click the button below to reset your password:</p>
            
            <div style="text-align: center;">
                <a href="{reset_link}" class="button">Reset Password</a>
            </div>
            
            <p>Or copy and paste this link into your browser:</p>
            <p style="word-break: break-all; color: #3498db;">{reset_link}</p>
            
            <p><strong>This link will expire in 1 hour.</strong></p>
            
            <p>If you didn't request this password reset, please ignore this email and your password will remain unchanged.</p>
            
            <div class="footer">
                <p>&copy; 2024 PENGYPATH. All rights reserved.</p>
                <p>This is an automated email. Please do not reply.</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    return send_email(to_email, subject, html_content)


def send_welcome_email(to_email, username):
    """
    Send welcome email after successful registration
    
    Args:
        to_email: Recipient email address
        username: Username of the user
    
    Returns:
        bool: True if email sent successfully, False otherwise
    """
    subject = "Welcome to PENGYPATH!"
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                font-family: Arial, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
            }}
            .container {{
                background-color: #f9f9f9;
                padding: 30px;
                border-radius: 10px;
                border: 1px solid #ddd;
            }}
            .header {{
                text-align: center;
                margin-bottom: 30px;
            }}
            .logo {{
                font-size: 24px;
                font-weight: bold;
                color: #3498db;
            }}
            .button {{
                display: inline-block;
                background-color: #3498db;
                color: white;
                padding: 15px 30px;
                text-decoration: none;
                border-radius: 5px;
                font-size: 16px;
                margin: 20px 0;
            }}
            .footer {{
                text-align: center;
                margin-top: 30px;
                font-size: 12px;
                color: #666;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <div class="logo">🎓 PENGYPATH</div>
                <h2>Welcome to the Family!</h2>
            </div>
            
            <p>Hi <strong>{username}</strong>,</p>
            
            <p>Welcome to PENGYPATH! We're excited to have you on board. Your account has been successfully created.</p>
            
            <p>PENGYPATH is your AI-powered career guidance system that helps you discover your ideal career path through personalized recommendations based on your skills, interests, and goals.</p>
            
            <h3>What's Next?</h3>
            <ul>
                <li>Complete your student profile</li>
                <li>Add your technical and soft skills</li>
                <li>Upload your projects and certifications</li>
                <li>Take assessments to get personalized career recommendations</li>
            </ul>
            
            <div style="text-align: center;">
                <a href="http://localhost:5000/dashboard" class="button">Get Started</a>
            </div>
            
            <p>If you have any questions, feel free to reach out to our support team.</p>
            
            <div class="footer">
                <p>&copy; 2024 PENGYPATH. All rights reserved.</p>
                <p>This is an automated email. Please do not reply.</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    return send_email(to_email, subject, html_content)
