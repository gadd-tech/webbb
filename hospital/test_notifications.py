"""
Comprehensive Notification System Test
Tests all 4 immediate notifications + SMS reminder scheduling
"""
import sys
import os
from datetime import datetime, timedelta

# Add parent directory to path
sys.path.insert(0, '/app/hospital')

from services import whatsapp_service, email_service, sms_service, reminder_scheduler

# Test appointment data with future appointment time
future_datetime = datetime.now() + timedelta(hours=4)
test_appointment = {
    'id': 999,
    'patient_name': 'Ramesh Kumar',
    'patient_email': 'ramesh.kumar@example.com',
    'patient_phone': '+919876543210',
    'patient_age': '45',
    'department': 'Cardiology',
    'doctor': 'Dr. Rajesh Kumar',
    'appointment_date': future_datetime.strftime('%Y-%m-%d'),
    'appointment_time': future_datetime.strftime('%I:%M %p'),
    'reason': 'Regular cardiac checkup and chest pain consultation',
    'status': 'Pending',
    'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
}

print("=" * 70)
print("TRINITY NEURO HOSPITAL - NOTIFICATION SYSTEM TEST")
print("=" * 70)
print()

# Test 1: WhatsApp to Hospital
print("📱 [1/5] Testing WhatsApp Alert to Hospital...")
print("-" * 70)
success, msg = whatsapp_service.send_hospital_alert(test_appointment)
print(f"   Status: {'✅ SUCCESS' if success else '⚠️  NOT CONFIGURED'}")
print(f"   Message: {msg}")
print()

# Test 2: WhatsApp to Patient  
print("📱 [2/5] Testing WhatsApp Confirmation to Patient...")
print("-" * 70)
success, msg = whatsapp_service.send_patient_confirmation(test_appointment)
print(f"   Status: {'✅ SUCCESS' if success else '⚠️  NOT CONFIGURED'}")
print(f"   Message: {msg}")
print()

# Test 3: Email to Hospital
print("📧 [3/5] Testing Email Notification to Hospital...")
print("-" * 70)
success, msg = email_service.send_hospital_notification(test_appointment)
print(f"   Status: {'✅ SUCCESS' if success else '⚠️  NOT CONFIGURED'}")
print(f"   Message: {msg}")
print()

# Test 4: Email to Patient
print("📧 [4/5] Testing Email Confirmation to Patient...")
print("-" * 70)
success, msg = email_service.send_patient_confirmation(test_appointment)
print(f"   Status: {'✅ SUCCESS' if success else '⚠️  NOT CONFIGURED'}")
print(f"   Message: {msg}")
print()

# Test 5: SMS Reminder Scheduling
print("📱 [5/5] Testing SMS Reminder Scheduling...")
print("-" * 70)
success, msg = reminder_scheduler.schedule_reminder(test_appointment)
print(f"   Status: {'✅ SUCCESS' if success else '⚠️  NOT CONFIGURED'}")
print(f"   Message: {msg}")
print()

# Configuration Status
print("=" * 70)
print("CONFIGURATION STATUS")
print("=" * 70)
print()

# Check WhatsApp
print("📱 WhatsApp Configuration:")
whatsapp_configured = all([
    os.getenv('TWILIO_ACCOUNT_SID'),
    os.getenv('TWILIO_AUTH_TOKEN'),
    os.getenv('TWILIO_WHATSAPP_NUMBER'),
    os.getenv('HOSPITAL_WHATSAPP_NUMBER')
])
print(f"   {'✅' if whatsapp_configured else '❌'} Twilio WhatsApp API")
if not whatsapp_configured:
    print("      Required: TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN")
    print("      Required: TWILIO_WHATSAPP_NUMBER, HOSPITAL_WHATSAPP_NUMBER")
print()

# Check Email
print("📧 Email Configuration:")
email_configured = all([
    os.getenv('EMAIL_ADDRESS'),
    os.getenv('EMAIL_PASSWORD'),
    os.getenv('HOSPITAL_RECEIVING_EMAIL')
])
print(f"   {'✅' if email_configured else '❌'} SMTP Email Service")
if not email_configured:
    print("      Required: EMAIL_ADDRESS, EMAIL_PASSWORD")
    print("      Required: HOSPITAL_RECEIVING_EMAIL")
print()

# Check SMS
print("📱 SMS Configuration:")
sms_configured = all([
    os.getenv('TWILIO_ACCOUNT_SID'),
    os.getenv('TWILIO_AUTH_TOKEN'),
    os.getenv('TWILIO_SMS_NUMBER')
])
print(f"   {'✅' if sms_configured else '❌'} Twilio SMS API")
if not sms_configured:
    print("      Required: TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN")
    print("      Required: TWILIO_SMS_NUMBER")
print()

# Scheduled Jobs
print("📅 Scheduled Reminders:")
jobs = reminder_scheduler.get_scheduled_jobs()
if jobs:
    print(f"   ✅ {len(jobs)} reminder(s) scheduled:")
    for job_id, next_run in jobs:
        print(f"      • {job_id}: {next_run}")
else:
    print("   No reminders currently scheduled")
print()

# Summary
print("=" * 70)
print("NOTIFICATION FLOW")
print("=" * 70)
print()
print("When patient books appointment:")
print()
print("  1. 📱 WhatsApp → Hospital    (Booking Alert)")
print("  2. 📱 WhatsApp → Patient     (Confirmation)")
print("  3. 📧 Email → Hospital       (Detailed Notification)")
print("  4. 📧 Email → Patient        (Confirmation)")
print("  5. 📱 SMS → Patient          (2 hours before - Scheduled)")
print()
print("=" * 70)
print("NEXT STEPS")
print("=" * 70)
print()
print("1. Configure credentials in .env file:")
print("   nano /app/hospital/.env")
print()
print("2. Get Twilio credentials:")
print("   https://console.twilio.com/")
print()
print("3. Generate Gmail App Password:")
print("   https://myaccount.google.com/apppasswords")
print()
print("4. Restart hospital service:")
print("   sudo supervisorctl restart hospital")
print()
print("5. Test booking:")
print("   https://healthvault-pro-2.preview.emergentagent.com/book-appointment")
print()
print("📖 Full Setup Guide: /app/hospital/NOTIFICATION_SETUP.md")
print("=" * 70)
