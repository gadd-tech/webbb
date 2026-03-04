# 📲 Notification System Setup Guide

## Overview

Trinity Neuro Hospital now has real-time notification system that automatically sends WhatsApp and Email alerts when patients book appointments.

## 🔔 Features

- ✅ **WhatsApp Notifications** - Instant alerts via Twilio WhatsApp API
- ✅ **Email Notifications** - Professional HTML emails via SMTP
- ✅ **Background Processing** - Non-blocking notifications using threads
- ✅ **Error Handling** - Graceful failure handling with logging
- ✅ **Production Ready** - Secure environment variable configuration

---

## 📋 Setup Instructions

### 1. Twilio WhatsApp Setup

#### Create Twilio Account
1. Go to [https://www.twilio.com/](https://www.twilio.com/)
2. Sign up for free trial account
3. Get **$15 free credit**

#### Get WhatsApp Sandbox Access
1. Go to Twilio Console → Messaging → Try it out → Send a WhatsApp message
2. Follow instructions to join sandbox (send code to Twilio number)
3. Note down:
   - **Account SID**
   - **Auth Token**
   - **WhatsApp From Number** (format: `whatsapp:+14155238886`)

#### Configure Hospital WhatsApp Number
- Format: `whatsapp:+[country_code][phone_number]`
- Example: `whatsapp:+919876543210`

---

### 2. Email (SMTP) Setup

#### Option A: Gmail (Recommended)

1. **Enable 2-Factor Authentication**
   - Go to [https://myaccount.google.com/security](https://myaccount.google.com/security)
   - Enable 2-Step Verification

2. **Create App Password**
   - Go to [https://myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords)
   - Select app: "Mail"
   - Select device: "Other (Custom name)" → Enter "Trinity Hospital"
   - Click Generate
   - Copy the 16-character password

3. **Configure**
   ```env
   MAIL_SERVER=smtp.gmail.com
   MAIL_PORT=587
   MAIL_USERNAME=your_email@gmail.com
   MAIL_PASSWORD=your_16_char_app_password
   HOSPITAL_EMAIL=your_email@gmail.com
   ```

#### Option B: Other SMTP Providers

- **Outlook/Hotmail**: `smtp-mail.outlook.com:587`
- **Yahoo**: `smtp.mail.yahoo.com:587`
- **Custom SMTP**: Use your provider's settings

---

### 3. Environment Configuration

#### Copy and Configure .env File

```bash
cd /app/hospital
cp .env.example .env
```

#### Edit .env File

```env
# Twilio WhatsApp
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
HOSPITAL_WHATSAPP_NUMBER=whatsapp:+919876543210

# Email SMTP
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=hospital@example.com
MAIL_PASSWORD=your_app_password
MAIL_DEFAULT_SENDER=Trinity Neuro <hospital@example.com>
HOSPITAL_EMAIL=admin@trinityhospital.com
```

---

### 4. Install Dependencies

```bash
cd /app/hospital
pip install twilio python-dotenv
```

---

### 5. Restart Application

```bash
sudo supervisorctl restart hospital
```

---

## 📱 Notification Flow

1. **Patient submits appointment form**
2. **Data saved to appointments.json**
3. **Background thread initiated**
4. **WhatsApp notification sent** (Twilio API)
5. **Email notification sent** (SMTP)
6. **User sees success message**
7. **Logs recorded** for debugging

---

## 🎨 Message Formats

### WhatsApp Message
```
🏥 *New Appointment Booking*

👤 *Patient:* John Doe
📞 *Phone:* +91-9876543210
📧 *Email:* john@example.com
🏥 *Department:* Cardiology
👨‍⚕️ *Doctor:* Dr. Sharma
📅 *Date:* 2024-12-25
⏰ *Time:* 10:00 AM
📝 *Reason:* Chest pain
📊 *Status:* Pending
🕐 *Booked At:* 2024-12-01 15:30:00

Please confirm this appointment with the patient.
```

### Email (HTML Format)
- Professional header with hospital branding
- Organized sections: Patient Info, Appointment Details, Reason
- Status badges
- Mobile-responsive design
- Call-to-action instructions

---

## 🔒 Security Best Practices

✅ **DO:**
- Use environment variables for all credentials
- Enable 2FA for email accounts
- Use App Passwords (never regular passwords)
- Keep .env file in .gitignore
- Rotate credentials periodically

❌ **DON'T:**
- Hardcode credentials in code
- Commit .env file to git
- Share credentials in chat/email
- Use production credentials in development

---

## 🧪 Testing

### Test WhatsApp Notification
```python
from services import whatsapp_service

test_data = {
    'id': 999,
    'patient_name': 'Test Patient',
    'patient_phone': '+91-9876543210',
    'patient_email': 'test@example.com',
    'department': 'Cardiology',
    'doctor': 'Dr. Test',
    'appointment_date': '2024-12-25',
    'appointment_time': '10:00 AM',
    'reason': 'Test appointment',
    'status': 'Pending',
    'created_at': '2024-12-01 15:30:00'
}

success, message = whatsapp_service.send_appointment_notification(test_data)
print(f"WhatsApp: {success} - {message}")
```

### Test Email Notification
```python
from services import email_service

success, message = email_service.send_appointment_notification(test_data)
print(f"Email: {success} - {message}")
```

---

## 📊 Monitoring & Logs

### Check Application Logs
```bash
tail -f /var/log/supervisor/hospital.out.log
```

### Check Error Logs
```bash
tail -f /var/log/supervisor/hospital.err.log
```

### Log Levels
- `INFO`: Successful notifications
- `WARNING`: Service not configured or failed
- `ERROR`: Critical failures

---

## 🆘 Troubleshooting

### WhatsApp Issues

**Problem:** "WhatsApp service not configured"
- **Solution:** Check if all Twilio env vars are set in .env

**Problem:** "Authentication failed"
- **Solution:** Verify Account SID and Auth Token

**Problem:** "Invalid phone number"
- **Solution:** Ensure format is `whatsapp:+[country_code][number]`

### Email Issues

**Problem:** "SMTP authentication failed"
- **Solution:** Check if using App Password (not regular password)

**Problem:** "Connection timeout"
- **Solution:** Verify SMTP server and port (587 for TLS)

**Problem:** "Emails going to spam"
- **Solution:** 
  - Verify sender email
  - Add SPF/DKIM records (advanced)
  - Use professional email domain

---

## 🔄 Failover Behavior

- If **WhatsApp fails** → Email still attempts to send
- If **Email fails** → WhatsApp still attempts to send
- User **always sees success** message (notifications happen in background)
- All failures are **logged** for monitoring

---

## 📝 Code Structure

```
/app/hospital/
├── services/
│   ├── __init__.py
│   ├── whatsapp_service.py    # Twilio WhatsApp integration
│   └── email_service.py        # SMTP email integration
├── app.py                      # Main Flask app (notification trigger)
├── .env                        # Environment variables (NEVER commit)
├── .env.example                # Template for environment variables
└── requirements.txt            # Python dependencies
```

---

## 🚀 Production Deployment

1. **Use production Twilio account** (upgrade from trial)
2. **Use custom domain email** (professional sender)
3. **Set up monitoring** (track notification failures)
4. **Enable rate limiting** (prevent spam)
5. **Add retry logic** (for failed notifications)
6. **Set up alerting** (notify admin if system fails)

---

## 💡 Future Enhancements

- [ ] SMS notifications (Twilio SMS)
- [ ] Patient confirmation emails
- [ ] Appointment reminders (24 hours before)
- [ ] Admin notification preferences
- [ ] Notification templates management
- [ ] Delivery status tracking

---

## 📞 Support

For issues or questions:
- Check logs first: `/var/log/supervisor/hospital.*.log`
- Review this documentation
- Contact development team

---

**Last Updated:** December 2024  
**Version:** 1.0.0
