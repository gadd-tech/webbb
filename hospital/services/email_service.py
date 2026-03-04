"""
Email Notification Service using SMTP
Sends appointment notifications to hospital email address
"""
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class EmailService:
    def __init__(self):
        """Initialize SMTP email service with environment variables"""
        self.smtp_server = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
        self.smtp_port = int(os.getenv('MAIL_PORT', 587))
        self.email_user = os.getenv('MAIL_USERNAME')
        self.email_password = os.getenv('MAIL_PASSWORD')
        self.sender_email = os.getenv('MAIL_DEFAULT_SENDER')
        self.hospital_email = os.getenv('HOSPITAL_EMAIL')
        
        if not all([self.email_user, self.email_password, self.hospital_email]):
            logger.warning("Email credentials not fully configured. Service will be disabled.")
            self.enabled = False
        else:
            self.enabled = True
            logger.info("Email service initialized successfully")
    
    def send_appointment_notification(self, appointment_data):
        """
        Send email notification for new appointment booking
        
        Args:
            appointment_data (dict): Appointment details
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if not self.enabled:
            logger.warning("Email service not configured. Skipping notification.")
            return False, "Email service not configured"
        
        try:
            # Create message
            msg = MIMEMultipart('alternative')
            msg['From'] = self.sender_email or self.email_user
            msg['To'] = self.hospital_email
            msg['Subject'] = f"New Appointment Booking - {appointment_data.get('patient_name')}"
            msg['Date'] = datetime.now().isoformat()
            
            # Create both plain text and HTML versions
            text_content = self._format_text_email(appointment_data)
            html_content = self._format_html_email(appointment_data)
            
            # Attach both versions
            msg.attach(MIMEText(text_content, 'plain'))
            msg.attach(MIMEText(html_content, 'html'))
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email_user, self.email_password)
                server.sendmail(
                    self.sender_email or self.email_user,
                    [self.hospital_email],
                    msg.as_string()
                )
            
            logger.info(f"Email notification sent successfully to {self.hospital_email}")
            return True, "Email sent successfully"
            
        except smtplib.SMTPAuthenticationError:
            error_msg = "SMTP authentication failed. Check email credentials."
            logger.error(error_msg)
            return False, error_msg
        except Exception as e:
            error_msg = f"Failed to send email notification: {str(e)}"
            logger.error(error_msg)
            return False, error_msg
    
    def _format_text_email(self, data):
        """Format appointment data as plain text email"""
        return f"""
New Appointment Booking Received

Patient Details:
----------------
Name: {data.get('patient_name')}
Age: {data.get('patient_age')}
Phone: {data.get('patient_phone')}
Email: {data.get('patient_email')}

Appointment Details:
-------------------
Department: {data.get('department')}
Doctor: {data.get('doctor')}
Date: {data.get('appointment_date')}
Time: {data.get('appointment_time')}
Status: {data.get('status', 'Pending')}

Reason for Visit:
{data.get('reason')}

Booking Information:
-------------------
Appointment ID: {data.get('id')}
Booked At: {data.get('created_at')}

Please contact the patient to confirm this appointment.

---
Trinity Neuro & Multispeciality Hospital
"""
    
    def _format_html_email(self, data):
        """Format appointment data as HTML email"""
        return f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 600px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            background-color: white;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #3B82F6 0%, #0EA5E9 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 24px;
        }}
        .content {{
            padding: 30px;
        }}
        .section {{
            margin-bottom: 25px;
        }}
        .section-title {{
            color: #3B82F6;
            font-size: 18px;
            font-weight: bold;
            margin-bottom: 10px;
            border-bottom: 2px solid #E5E7EB;
            padding-bottom: 5px;
        }}
        .detail-row {{
            display: flex;
            padding: 8px 0;
            border-bottom: 1px solid #f0f0f0;
        }}
        .detail-label {{
            font-weight: 600;
            width: 150px;
            color: #6B7280;
        }}
        .detail-value {{
            flex: 1;
            color: #111827;
        }}
        .status-badge {{
            display: inline-block;
            padding: 5px 15px;
            background-color: #FEF3C7;
            color: #92400E;
            border-radius: 20px;
            font-weight: 600;
            font-size: 12px;
        }}
        .reason-box {{
            background-color: #F9FAFB;
            padding: 15px;
            border-radius: 8px;
            border-left: 4px solid #3B82F6;
            margin-top: 10px;
        }}
        .footer {{
            background-color: #F9FAFB;
            padding: 20px;
            text-align: center;
            font-size: 12px;
            color: #6B7280;
        }}
        .action-button {{
            display: inline-block;
            margin-top: 20px;
            padding: 12px 30px;
            background-color: #3B82F6;
            color: white;
            text-decoration: none;
            border-radius: 6px;
            font-weight: 600;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏥 New Appointment Booking</h1>
        </div>
        
        <div class="content">
            <div class="section">
                <div class="section-title">Patient Information</div>
                <div class="detail-row">
                    <span class="detail-label">Name:</span>
                    <span class="detail-value"><strong>{data.get('patient_name')}</strong></span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Age:</span>
                    <span class="detail-value">{data.get('patient_age')} years</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Phone:</span>
                    <span class="detail-value">{data.get('patient_phone')}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Email:</span>
                    <span class="detail-value">{data.get('patient_email')}</span>
                </div>
            </div>
            
            <div class="section">
                <div class="section-title">Appointment Details</div>
                <div class="detail-row">
                    <span class="detail-label">Department:</span>
                    <span class="detail-value"><strong>{data.get('department')}</strong></span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Doctor:</span>
                    <span class="detail-value"><strong>{data.get('doctor')}</strong></span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Date:</span>
                    <span class="detail-value">{data.get('appointment_date')}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Time:</span>
                    <span class="detail-value">{data.get('appointment_time')}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Status:</span>
                    <span class="detail-value"><span class="status-badge">{data.get('status', 'Pending')}</span></span>
                </div>
            </div>
            
            <div class="section">
                <div class="section-title">Reason for Visit</div>
                <div class="reason-box">
                    {data.get('reason')}
                </div>
            </div>
            
            <div class="section">
                <div class="section-title">Booking Information</div>
                <div class="detail-row">
                    <span class="detail-label">Appointment ID:</span>
                    <span class="detail-value">#{data.get('id')}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Booked At:</span>
                    <span class="detail-value">{data.get('created_at')}</span>
                </div>
            </div>
            
            <div style="text-align: center;">
                <p><strong>⚠️ Action Required:</strong> Please contact the patient to confirm this appointment.</p>
            </div>
        </div>
        
        <div class="footer">
            <p><strong>Trinity Neuro & Multispeciality Hospital</strong></p>
            <p>This is an automated notification. Please do not reply to this email.</p>
        </div>
    </div>
</body>
</html>
"""


# Create singleton instance
email_service = EmailService()
