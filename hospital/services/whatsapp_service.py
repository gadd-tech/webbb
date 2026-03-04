"""
WhatsApp Notification Service using Twilio API
Sends appointment notifications to hospital WhatsApp number
"""
import os
from twilio.rest import Client
import logging

logger = logging.getLogger(__name__)

class WhatsAppService:
    def __init__(self):
        """Initialize Twilio WhatsApp client with environment variables"""
        self.account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.whatsapp_from = os.getenv('TWILIO_WHATSAPP_FROM')  # Format: whatsapp:+14155238886
        self.hospital_whatsapp = os.getenv('HOSPITAL_WHATSAPP_NUMBER')  # Format: whatsapp:+919876543210
        
        if not all([self.account_sid, self.auth_token, self.whatsapp_from, self.hospital_whatsapp]):
            logger.warning("WhatsApp credentials not fully configured. Service will be disabled.")
            self.client = None
        else:
            try:
                self.client = Client(self.account_sid, self.auth_token)
                logger.info("WhatsApp service initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize Twilio client: {str(e)}")
                self.client = None
    
    def send_appointment_notification(self, appointment_data):
        """
        Send WhatsApp notification for new appointment booking
        
        Args:
            appointment_data (dict): Appointment details
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if not self.client:
            logger.warning("WhatsApp service not configured. Skipping notification.")
            return False, "WhatsApp service not configured"
        
        try:
            # Format the WhatsApp message
            message_body = self._format_appointment_message(appointment_data)
            
            # Send WhatsApp message
            message = self.client.messages.create(
                from_=self.whatsapp_from,
                body=message_body,
                to=self.hospital_whatsapp
            )
            
            logger.info(f"WhatsApp notification sent successfully. SID: {message.sid}")
            return True, f"WhatsApp sent: {message.sid}"
            
        except Exception as e:
            error_msg = f"Failed to send WhatsApp notification: {str(e)}"
            logger.error(error_msg)
            return False, error_msg
    
    def _format_appointment_message(self, data):
        """
        Format appointment data into WhatsApp message
        
        Args:
            data (dict): Appointment details
            
        Returns:
            str: Formatted message
        """
        message = f"""🏥 *New Appointment Booking*

👤 *Patient:* {data.get('patient_name')}
📞 *Phone:* {data.get('patient_phone')}
📧 *Email:* {data.get('patient_email')}
🏥 *Department:* {data.get('department')}
👨‍⚕️ *Doctor:* {data.get('doctor')}
📅 *Date:* {data.get('appointment_date')}
⏰ *Time:* {data.get('appointment_time')}
📝 *Reason:* {data.get('reason')}
📊 *Status:* {data.get('status', 'Pending')}
🕐 *Booked At:* {data.get('created_at')}

Please confirm this appointment with the patient."""
        
        return message


# Create singleton instance
whatsapp_service = WhatsAppService()
