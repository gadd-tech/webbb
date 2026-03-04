"""
SMS Reminder Service using Twilio SMS API
Sends appointment reminders to patients only
"""
import os
from twilio.rest import Client
import logging

logger = logging.getLogger(__name__)

class SMSService:
    def __init__(self):
        """Initialize Twilio SMS client"""
        self.account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.sms_from = os.getenv('TWILIO_SMS_NUMBER')  # Format: +14155551234
        self.hospital_name = os.getenv('HOSPITAL_NAME', 'Trinity Neuro Hospital')
        
        if not all([self.account_sid, self.auth_token, self.sms_from]):
            logger.warning("SMS credentials not configured. Service will be disabled.")
            self.client = None
        else:
            try:
                self.client = Client(self.account_sid, self.auth_token)
                logger.info("SMS service initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize Twilio SMS client: {str(e)}")
                self.client = None
    
    def send_appointment_reminder(self, appointment_data):
        """
        Send SMS reminder to patient (2 hours before appointment)
        
        Args:
            appointment_data (dict): Appointment details
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if not self.client:
            return False, "SMS service not configured"
        
        try:
            # Format patient phone number for SMS
            patient_phone = appointment_data.get('patient_phone', '')
            # Clean phone number (remove spaces, dashes, whatsapp: prefix)
            patient_phone = patient_phone.replace('whatsapp:', '').replace(' ', '').replace('-', '')
            
            # Ensure it starts with +
            if not patient_phone.startswith('+'):
                patient_phone = f"+{patient_phone}"
            
            message_body = f"""Reminder: You have an appointment with {appointment_data.get('doctor')} ({appointment_data.get('department')}) today at {appointment_data.get('appointment_time')}.

Please reach 15 minutes early.

- {self.hospital_name}

ID: #{appointment_data.get('id')}"""
            
            message = self.client.messages.create(
                from_=self.sms_from,
                body=message_body,
                to=patient_phone
            )
            
            logger.info(f"SMS reminder sent to {patient_phone}. SID: {message.sid}")
            return True, f"SMS sent: {message.sid}"
            
        except Exception as e:
            error_msg = f"Failed to send SMS reminder: {str(e)}"
            logger.error(error_msg)
            return False, error_msg


# Create singleton instance
sms_service = SMSService()
