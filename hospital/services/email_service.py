"""
Email Notification Service using SMTP
Handles both hospital notifications and patient confirmations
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
        """Initialize SMTP email service"""
        self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        self.smtp_port = int(os.getenv('SMTP_PORT', 587))
        self.email_user = os.getenv('EMAIL_ADDRESS')
        self.email_password = os.getenv('EMAIL_PASSWORD')
        self.sender_email = os.getenv('EMAIL_ADDRESS')
        self.hospital_email = os.getenv('HOSPITAL_RECEIVING_EMAIL')
        self.hospital_name = os.getenv('HOSPITAL_NAME', 'Trinity Neuro & Multispeciality Hospital')
        self.hospital_contact = os.getenv('HOSPITAL_CONTACT_NUMBER', '+91-1800-123-4567')
        
        if not all([self.email_user, self.email_password]):
            logger.warning("Email credentials not configured. Service will be disabled.")
            self.enabled = False
        else:
            self.enabled = True
            logger.info("Email service initialized successfully")
    
    def send_hospital_notification(self, appointment_data):
        """
        Send detailed email to hospital about new booking
        
        Args:
            appointment_data (dict): Appointment details
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if not self.enabled or not self.hospital_email:
            return False, "Hospital email not configured"
        
        try:
            msg = MIMEMultipart('alternative')
            msg['From'] = self.sender_email
            msg['To'] = self.hospital_email
            msg['Subject'] = f"New Appointment Booking - {appointment_data.get('patient_name')}"
            msg['Date'] = datetime.now().isoformat()
            
            html_content = self._format_hospital_email_html(appointment_data)
            msg.attach(MIMEText(html_content, 'html'))
            
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email_user, self.email_password)
                server.sendmail(self.sender_email, [self.hospital_email], msg.as_string())
            
            logger.info(f"Hospital email sent to {self.hospital_email}")
            return True, "Hospital email sent successfully"
            
        except Exception as e:
            error_msg = f"Failed to send hospital email: {str(e)}"
            logger.error(error_msg)
            return False, error_msg
    
    def send_patient_confirmation(self, appointment_data):
        """
        Send confirmation email to patient
        
        Args:
            appointment_data (dict): Appointment details
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if not self.enabled:
            return False, "Email service not configured"
        
        patient_email = appointment_data.get('patient_email')
        if not patient_email:
            return False, "Patient email not provided"
        
        try:
            msg = MIMEMultipart('alternative')
            msg['From'] = self.sender_email
            msg['To'] = patient_email
            msg['Subject'] = f"Appointment Confirmation - {self.hospital_name}"
            msg['Date'] = datetime.now().isoformat()
            
            html_content = self._format_patient_email_html(appointment_data)
            msg.attach(MIMEText(html_content, 'html'))
            
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email_user, self.email_password)
                server.sendmail(self.sender_email, [patient_email], msg.as_string())
            
            logger.info(f"Patient confirmation email sent to {patient_email}")
            return True, "Patient confirmation sent successfully"
            
        except Exception as e:
            error_msg = f"Failed to send patient confirmation email: {str(e)}"
            logger.error(error_msg)
            return False, error_msg
    
    def _format_hospital_email_html(self, data):
        """Format hospital notification email HTML"""
        return f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        body {{ font-family: 'Segoe UI', sans-serif; line-height: 1.6; color: #333; background-color: #f5f5f5; padding: 20px; }}
        .container {{ max-width: 600px; margin: 0 auto; background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        .header {{ background: linear-gradient(135deg, #3B82F6 0%, #0EA5E9 100%); color: white; padding: 30px; text-align: center; }}
        .header h1 {{ margin: 0; font-size: 24px; }}
        .content {{ padding: 30px; }}
        .section {{ margin-bottom: 25px; }}
        .section-title {{ color: #3B82F6; font-size: 18px; font-weight: bold; margin-bottom: 15px; border-bottom: 2px solid #E5E7EB; padding-bottom: 8px; }}
        .detail-row {{ display: flex; padding: 10px 0; border-bottom: 1px solid #f0f0f0; }}
        .detail-label {{ font-weight: 600; width: 160px; color: #6B7280; }}
        .detail-value {{ flex: 1; color: #111827; font-weight: 500; }}
        .status-badge {{ display: inline-block; padding: 6px 16px; background-color: #FEF3C7; color: #92400E; border-radius: 20px; font-weight: 600; font-size: 13px; }}
        .reason-box {{ background-color: #F9FAFB; padding: 15px; border-radius: 8px; border-left: 4px solid #3B82F6; margin-top: 10px; }}
        .alert-box {{ background-color: #FEF2F2; border-left: 4px solid #EF4444; padding: 15px; border-radius: 8px; margin-top: 20px; }}
        .footer {{ background-color: #F9FAFB; padding: 20px; text-align: center; font-size: 12px; color: #6B7280; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏥 New Appointment Booking</h1>
            <p style="margin: 10px 0 0 0; font-size: 14px;">Immediate Action Required</p>
        </div>
        
        <div class="content">
            <div class="section">
                <div class="section-title">📋 Patient Information</div>
                <div class="detail-row">
                    <span class="detail-label">Full Name:</span>
                    <span class="detail-value">{data.get('patient_name')}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Age:</span>
                    <span class="detail-value">{data.get('patient_age')} years</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Phone Number:</span>
                    <span class="detail-value"><strong>{data.get('patient_phone')}</strong></span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Email Address:</span>
                    <span class="detail-value">{data.get('patient_email')}</span>
                </div>
            </div>
            
            <div class="section">
                <div class="section-title">🏥 Appointment Details</div>
                <div class="detail-row">
                    <span class="detail-label">Department:</span>
                    <span class="detail-value"><strong>{data.get('department')}</strong></span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Assigned Doctor:</span>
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
                <div class="section-title">📝 Reason for Visit</div>
                <div class="reason-box">{data.get('reason')}</div>
            </div>
            
            <div class="section">
                <div class="section-title">ℹ️ Booking Information</div>
                <div class="detail-row">
                    <span class="detail-label">Appointment ID:</span>
                    <span class="detail-value">#{data.get('id')}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Booked At:</span>
                    <span class="detail-value">{data.get('created_at')}</span>
                </div>
            </div>
            
            <div class="alert-box">
                <strong>⚠️ Action Required:</strong> Please contact the patient at <strong>{data.get('patient_phone')}</strong> to confirm this appointment within 24 hours.
            </div>
        </div>
        
        <div class="footer">
            <p><strong>{self.hospital_name}</strong></p>
            <p>This is an automated notification from the appointment booking system.</p>
        </div>
    </div>
</body>
</html>
"""
    
    def _format_patient_email_html(self, data):
        """Format patient confirmation email HTML"""
        return f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        body {{ font-family: 'Segoe UI', sans-serif; line-height: 1.6; color: #333; background-color: #f5f5f5; padding: 20px; }}
        .container {{ max-width: 600px; margin: 0 auto; background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        .header {{ background: linear-gradient(135deg, #10B981 0%, #059669 100%); color: white; padding: 40px 30px; text-align: center; }}
        .header h1 {{ margin: 0; font-size: 28px; }}
        .checkmark {{ font-size: 50px; margin-bottom: 10px; }}
        .content {{ padding: 30px; }}
        .greeting {{ font-size: 18px; margin-bottom: 20px; color: #111827; }}
        .info-box {{ background: linear-gradient(135deg, #EFF6FF 0%, #DBEAFE 100%); border-radius: 12px; padding: 25px; margin: 20px 0; border: 2px solid #3B82F6; }}
        .info-row {{ display: flex; padding: 10px 0; }}
        .info-label {{ font-weight: 600; width: 140px; color: #1E40AF; }}
        .info-value {{ flex: 1; color: #1F2937; font-weight: 500; }}
        .instructions {{ background-color: #FEF3C7; border-left: 4px solid #F59E0B; padding: 20px; border-radius: 8px; margin: 25px 0; }}
        .instructions-title {{ font-weight: bold; color: #92400E; margin-bottom: 10px; font-size: 16px; }}
        .contact-box {{ background-color: #F9FAFB; padding: 20px; border-radius: 8px; margin-top: 25px; text-align: center; }}
        .footer {{ background-color: #F9FAFB; padding: 25px; text-align: center; font-size: 13px; color: #6B7280; }}
        .button {{ display: inline-block; padding: 14px 30px; background-color: #3B82F6; color: white; text-decoration: none; border-radius: 8px; font-weight: 600; margin-top: 15px; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="checkmark">✅</div>
            <h1>Appointment Confirmed!</h1>
            <p style="margin: 10px 0 0 0; font-size: 15px; opacity: 0.9;">Your booking has been successfully received</p>
        </div>
        
        <div class="content">
            <div class="greeting">
                Dear <strong>{data.get('patient_name')}</strong>,
            </div>
            
            <p>Thank you for choosing <strong>{self.hospital_name}</strong>. Your appointment has been successfully booked with our specialist.</p>
            
            <div class="info-box">
                <div style="font-size: 18px; font-weight: bold; color: #1E40AF; margin-bottom: 15px;">📅 Your Appointment Details</div>
                <div class="info-row">
                    <span class="info-label">Doctor:</span>
                    <span class="info-value">{data.get('doctor')}</span>
                </div>
                <div class="info-row">
                    <span class="info-label">Department:</span>
                    <span class="info-value">{data.get('department')}</span>
                </div>
                <div class="info-row">
                    <span class="info-label">Date:</span>
                    <span class="info-value"><strong>{data.get('appointment_date')}</strong></span>
                </div>
                <div class="info-row">
                    <span class="info-label">Time:</span>
                    <span class="info-value"><strong>{data.get('appointment_time')}</strong></span>
                </div>
                <div class="info-row">
                    <span class="info-label">Appointment ID:</span>
                    <span class="info-value">#{data.get('id')}</span>
                </div>
            </div>
            
            <div class="instructions">
                <div class="instructions-title">⏰ Important Instructions</div>
                <ul style="margin: 10px 0; padding-left: 20px;">
                    <li style="margin-bottom: 8px;">Please arrive <strong>15 minutes before</strong> your scheduled appointment time</li>
                    <li style="margin-bottom: 8px;">Bring a valid ID proof and previous medical records (if any)</li>
                    <li style="margin-bottom: 8px;">You will receive an SMS reminder 2 hours before your appointment</li>
                    <li>Wear a mask and follow COVID-19 safety protocols</li>
                </ul>
            </div>
            
            <div class="contact-box">
                <div style="font-weight: bold; margin-bottom: 10px; color: #111827; font-size: 16px;">Need to Reschedule or Cancel?</div>
                <p style="margin: 10px 0;">Contact us at least 24 hours in advance</p>
                <div style="margin-top: 15px;">
                    <div style="margin: 5px 0;"><strong>📞 Phone:</strong> {self.hospital_contact}</div>
                    <div style="margin: 5px 0;"><strong>📧 Email:</strong> {self.hospital_email}</div>
                </div>
            </div>
            
            <div style="text-align: center; margin-top: 30px; color: #6B7280;">
                <p>We look forward to serving you with excellence in healthcare.</p>
            </div>
        </div>
        
        <div class="footer">
            <p style="font-size: 15px; font-weight: 600; color: #111827; margin-bottom: 10px;">{self.hospital_name}</p>
            <p>123 Medical District, Healthcare City, HC 560001</p>
            <p style="margin-top: 15px;">This is an automated confirmation. Please do not reply to this email.</p>
        </div>
    </div>
</body>
</html>
"""


# Create singleton instance
email_service = EmailService()
