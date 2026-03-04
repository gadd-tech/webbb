"""
Demo Script: Test Notification System
This script demonstrates how the notification system works
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, '/app/hospital')

from services.whatsapp_service import whatsapp_service
from services.email_service import email_service

# Test appointment data
test_appointment = {
    'id': 100,
    'patient_name': 'Ramesh Kumar',
    'patient_email': 'ramesh.kumar@example.com',
    'patient_phone': '+91-9876543210',
    'patient_age': '45',
    'department': 'Cardiology',
    'doctor': 'Dr. Rajesh Kumar',
    'appointment_date': '10 March 2026',
    'appointment_time': '10:00 AM',
    'reason': 'Regular cardiac checkup and chest pain consultation',
    'status': 'Pending',
    'created_at': '2026-03-04 12:30:00'
}

print("="*60)
print("TRINITY NEURO HOSPITAL - NOTIFICATION SYSTEM TEST")
print("="*60)
print()

# Test WhatsApp Service
print("📱 Testing WhatsApp Notification Service...")
print("-" * 60)
whatsapp_success, whatsapp_msg = whatsapp_service.send_appointment_notification(test_appointment)
if whatsapp_success:
    print("✅ WhatsApp: SUCCESS")
    print(f"   Message: {whatsapp_msg}")
else:
    print("⚠️  WhatsApp: NOT CONFIGURED")
    print(f"   Status: {whatsapp_msg}")
    print("   💡 To enable: Configure Twilio credentials in .env file")
print()

# Test Email Service
print("📧 Testing Email Notification Service...")
print("-" * 60)
email_success, email_msg = email_service.send_appointment_notification(test_appointment)
if email_success:
    print("✅ Email: SUCCESS")
    print(f"   Message: {email_msg}")
else:
    print("⚠️  Email: NOT CONFIGURED")
    print(f"   Status: {email_msg}")
    print("   💡 To enable: Configure SMTP credentials in .env file")
print()

# Summary
print("="*60)
print("CONFIGURATION STATUS")
print("="*60)
print()

# Check WhatsApp config
print("📱 WhatsApp Configuration:")
whatsapp_configured = all([
    os.getenv('TWILIO_ACCOUNT_SID'),
    os.getenv('TWILIO_AUTH_TOKEN'),
    os.getenv('TWILIO_WHATSAPP_FROM'),
    os.getenv('HOSPITAL_WHATSAPP_NUMBER')
])
if whatsapp_configured:
    print("   ✅ All credentials configured")
else:
    print("   ❌ Missing credentials")
    print("   Required in .env:")
    print("      - TWILIO_ACCOUNT_SID")
    print("      - TWILIO_AUTH_TOKEN")
    print("      - TWILIO_WHATSAPP_FROM")
    print("      - HOSPITAL_WHATSAPP_NUMBER")
print()

# Check Email config
print("📧 Email Configuration:")
email_configured = all([
    os.getenv('MAIL_USERNAME'),
    os.getenv('MAIL_PASSWORD'),
    os.getenv('HOSPITAL_EMAIL')
])
if email_configured:
    print("   ✅ All credentials configured")
else:
    print("   ❌ Missing credentials")
    print("   Required in .env:")
    print("      - MAIL_USERNAME")
    print("      - MAIL_PASSWORD")
    print("      - HOSPITAL_EMAIL")
print()

print("="*60)
print("NEXT STEPS")
print("="*60)
print()
print("1. Copy .env.example to .env:")
print("   cp /app/hospital/.env.example /app/hospital/.env")
print()
print("2. Edit .env and add your credentials:")
print("   nano /app/hospital/.env")
print()
print("3. Get Twilio credentials:")
print("   https://console.twilio.com/")
print()
print("4. Get Gmail App Password:")
print("   https://myaccount.google.com/apppasswords")
print()
print("5. Restart the hospital service:")
print("   sudo supervisorctl restart hospital")
print()
print("6. Test appointment booking:")
print("   Visit: https://healthvault-pro-2.preview.emergentagent.com/book-appointment")
print()
print("📖 Full documentation: /app/hospital/NOTIFICATION_SETUP.md")
print("="*60)
