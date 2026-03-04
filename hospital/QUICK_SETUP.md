# 🚀 Quick Start: Notification Setup (5 Minutes)

## Step 1: Get Twilio WhatsApp Credentials (2 min)

1. **Sign up**: [https://www.twilio.com/try-twilio](https://www.twilio.com/try-twilio)
2. **Get $15 free credit** (no credit card needed)
3. **Go to Console**: [https://console.twilio.com/](https://console.twilio.com/)
4. **Copy these values**:
   - Account SID: `ACxxxxxxxxxxxxxxxxxx`
   - Auth Token: Click "Show" to reveal
5. **WhatsApp Sandbox**: Console → Messaging → Try WhatsApp → Join sandbox
   - Send message to Twilio number as instructed
   - Note the sandbox number: `whatsapp:+14155238886`

## Step 2: Get Gmail App Password (2 min)

1. **Enable 2FA**: [https://myaccount.google.com/security](https://myaccount.google.com/security)
2. **Generate App Password**: [https://myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords)
   - Select: Mail
   - Device: Other → "Trinity Hospital"
   - Click Generate
   - Copy 16-character password (e.g., `abcd efgh ijkl mnop`)

## Step 3: Configure .env File (1 min)

```bash
cd /app/hospital
nano .env
```

**Update these lines**:
```env
TWILIO_ACCOUNT_SID=AC1234567890abcdef  # Your Account SID
TWILIO_AUTH_TOKEN=your_auth_token       # Your Auth Token
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886  # Twilio sandbox number
HOSPITAL_WHATSAPP_NUMBER=whatsapp:+919876543210  # Hospital's WhatsApp

MAIL_USERNAME=yourhospital@gmail.com    # Your Gmail
MAIL_PASSWORD=abcd efgh ijkl mnop       # 16-char App Password
MAIL_DEFAULT_SENDER=Trinity Hospital <yourhospital@gmail.com>
HOSPITAL_EMAIL=yourhospital@gmail.com   # Where to receive notifications
```

Save: `Ctrl+X` → `Y` → `Enter`

## Step 4: Restart & Test (30 sec)

```bash
# Restart service
sudo supervisorctl restart hospital

# Test notifications
python3 /app/hospital/test_notifications.py

# Book test appointment
# Visit: https://healthvault-pro-2.preview.emergentagent.com/book-appointment
```

---

## ✅ What Happens When Patient Books?

1. **Patient fills form** → Clicks "Book Appointment"
2. **Data saved** to `appointments.json`
3. **WhatsApp sent** to hospital number (instant)
4. **Email sent** to hospital email (instant)
5. **User sees** success message
6. **Admin can view** in Admin Dashboard

---

## 📱 Example WhatsApp Message

```
🏥 *New Appointment Booking*

👤 *Patient:* Ramesh Kumar
📞 *Phone:* +91-9876543210
📧 *Email:* ramesh@example.com
🏥 *Department:* Cardiology
👨‍⚕️ *Doctor:* Dr. Rajesh Kumar
📅 *Date:* 10 March 2026
⏰ *Time:* 10:00 AM
📝 *Reason:* Chest pain consultation
📊 *Status:* Pending
🕐 *Booked At:* 2026-03-04 12:30:00

Please confirm this appointment with the patient.
```

---

## 📧 Example Email (HTML)

Professional email with:
- Hospital branding header
- Patient information section
- Appointment details with status badge
- Reason for visit in highlighted box
- Booking ID and timestamp
- Call-to-action footer

---

## 🔍 Verify Setup

```bash
# Check logs
tail -f /var/log/supervisor/hospital.err.log

# Should see:
# ✅ "WhatsApp notification sent successfully"
# ✅ "Email notification sent successfully"

# If errors:
# ❌ Check .env credentials
# ❌ Verify Twilio sandbox is active
# ❌ Confirm Gmail App Password is correct
```

---

## 💡 Production Tips

1. **Upgrade Twilio** to paid account (remove "Free Trial" from messages)
2. **Custom domain** email (looks more professional)
3. **Monitor** notification logs daily
4. **Backup** .env file securely
5. **Test** after any server restart

---

## 🆘 Common Issues

**WhatsApp not sending?**
- Check if you joined Twilio sandbox
- Verify Account SID and Auth Token
- Ensure number format: `whatsapp:+[countrycode][number]`

**Email going to spam?**
- Using App Password? (not regular password)
- Check sender email is valid
- Verify SMTP port 587

**Both not working?**
- Run: `python3 /app/hospital/test_notifications.py`
- Check: `/var/log/supervisor/hospital.err.log`
- Restart: `sudo supervisorctl restart hospital`

---

## 📚 Full Documentation

See: `/app/hospital/NOTIFICATION_SETUP.md`

---

**Ready in 5 minutes! 🚀**
