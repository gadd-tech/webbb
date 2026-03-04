"""
WhatsApp Notification Service using Twilio API
Handles both hospital alerts and patient confirmations
"""
import os
from twilio.rest import Client
import logging

logger = logging.getLogger(__name__)

class WhatsAppService:
    def __init__(self):
        """Initialize Twilio WhatsApp client"""
        self.account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.whatsapp_from = os.getenv('TWILIO_WHATSAPP_NUMBER')  # Format: whatsapp:+14155238886
        self.hospital_whatsapp = os.getenv('HOSPITAL_WHATSAPP_NUMBER')  # Format: whatsapp:+919876543210
        self.hospital_contact = os.getenv('HOSPITAL_CONTACT_NUMBER', '+91-1800-123-4567')
        
        if not all([self.account_sid, self.auth_token, self.whatsapp_from]):
            logger.warning("WhatsApp credentials not configured. Service will be disabled.")
            self.client = None
        else:
            try:
                self.client = Client(self.account_sid, self.auth_token)
                logger.info("WhatsApp service initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize Twilio client: {str(e)}")
                self.client = None
    
    def send_hospital_alert(self, appointment_data):
        """
        Send WhatsApp alert to hospital about new booking
        
        Args:
            appointment_data (dict): Appointment details
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if not self.client or not self.hospital_whatsapp:
            return False, "WhatsApp service not configured"
        
        try:
            message_body = f"""🏥 *New Appointment Booking*

📋 *Patient Details:*
• Name: {appointment_data.get('patient_name')}
• Phone: {appointment_data.get('patient_phone')}
• Email: {appointment_data.get('patient_email')}
• Age: {appointment_data.get('patient_age')} years

🏥 *Appointment Information:*
• Department: {appointment_data.get('department')}
• Doctor: {appointment_data.get('doctor')}
• Date: {appointment_data.get('appointment_date')}
• Time: {appointment_data.get('appointment_time')}

📝 *Reason for Visit:*
{appointment_data.get('reason')}

📊 *Status:* {appointment_data.get('status', 'Pending')}
🆔 *Booking ID:* #{appointment_data.get('id')}
🕐 *Booked At:* {appointment_data.get('created_at')}

⚠️ *Action Required:* Please contact the patient to confirm this appointment."""
            
            message = self.client.messages.create(
                from_=self.whatsapp_from,
                body=message_body,
                to=self.hospital_whatsapp
            )
            
            logger.info(f"Hospital WhatsApp alert sent. SID: {message.sid}")
            return True, f"Hospital alert sent: {message.sid}"
            
        except Exception as e:
            error_msg = f"Failed to send hospital WhatsApp alert: {str(e)}"
            logger.error(error_msg)
            return False, error_msg
    
    def send_patient_confirmation(self, appointment_data):
        """
        Send WhatsApp confirmation to patient
        
        Args:
            appointment_data (dict): Appointment details
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if not self.client:
            return False, "WhatsApp service not configured"
        
        try:
            # Format patient phone number for WhatsApp
            patient_phone = appointment_data.get('patient_phone', '')
            # Remove any spaces, dashes, and ensure whatsapp: prefix
            patient_phone = patient_phone.replace(' ', '').replace('-', '')
            if not patient_phone.startswith('whatsapp:'):
                patient_phone = f"whatsapp:{patient_phone}"
            
            message_body = f"""Dear {appointment_data.get('patient_name')},

✅ Your appointment has been successfully booked!

👨‍⚕️ *Doctor:* {appointment_data.get('doctor')}
🏥 *Department:* {appointment_data.get('department')}
📅 *Date:* {appointment_data.get('appointment_date')}
⏰ *Time:* {appointment_data.get('appointment_time')}

📍 *Trinity Neuro & Multispeciality Hospital*

⏰ Please arrive 15 minutes before your appointment time.

📞 *For emergencies, call:* {self.hospital_contact}

🆔 *Appointment ID:* #{appointment_data.get('id')}

You will receive a reminder 2 hours before your appointment.

Thank you for choosing Trinity Neuro Hospital! 🏥"""
            
            message = self.client.messages.create(
                from_=self.whatsapp_from,
                body=message_body,
                to=patient_phone
            )
            
            logger.info(f"Patient WhatsApp confirmation sent to {patient_phone}. SID: {message.sid}")
            return True, f"Patient confirmation sent: {message.sid}"
            
        except Exception as e:
            error_msg = f"Failed to send patient WhatsApp confirmation: {str(e)}"
            logger.error(error_msg)
            return False, error_msg


# Create singleton instance
whatsapp_service = WhatsAppService()
