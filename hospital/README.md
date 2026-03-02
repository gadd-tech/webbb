# Trinity Neuro & Multispeciality Hospital Website

A professional, corporate-level Multi-Speciality Hospital Website built with Flask and JSON-based database.

## 🏥 About

Trinity Neuro & Multispeciality Hospital website is a comprehensive medical platform featuring a modern, trustworthy design comparable to top-tier hospitals like Apollo and Fortis. Built for real-world deployment with production-ready code quality.

## 🚀 Features

### Public Website
- **Home Page**: Modern hero section with call-to-action buttons
- **About Us**: Hospital story, values, and world-class facilities
- **15 Medical Departments**:
  - Cardiology
  - Neurology
  - Orthopedics
  - Pediatrics
  - Gynecology
  - Oncology
  - General Medicine
  - ENT
  - Dermatology
  - Radiology
  - Emergency & Trauma
  - ICU
  - Diagnostics
  - Physiotherapy
  - Urology
- **Doctor Profiles**: Dynamic doctor listings with qualifications and specializations
- **Appointment Booking**: Multi-step form with department and doctor selection
- **Contact Page**: Full contact information and inquiry form
- **Emergency Services**: 24/7 emergency information and quick contact

### Admin Panel
- **Secure Authentication**: Password-hashed login system
- **Dashboard**: Statistics overview with appointment counts
- **Appointment Management**: 
  - View all appointments
  - Filter by status (Pending/Confirmed/Completed/Cancelled)
  - Update appointment status
- **Doctor Management**: Add, edit, and delete doctors
- **Department Management**: Add, edit, and delete departments

## 💻 Tech Stack

- **Backend**: Python Flask 3.0.0
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Database**: JSON file-based storage (easily migrates to MySQL)
- **Styling**: Tailwind CSS (CDN)
- **Icons**: Font Awesome 6.5.1
- **Typography**: Merriweather (headings) + Plus Jakarta Sans (body)

## 🎨 Design

- **Color Scheme**: 
  - Primary: Trinity Navy (#0F172A)
  - Secondary: Medical Teal (#0D9488)
  - Accent: Tech Blue (#0EA5E9)
- **Theme**: Medical Blue + White corporate theme
- **Responsive**: Mobile-first design
- **Professional**: Clean, modern, trustworthy appearance

## 📁 Project Structure

```
hospital_project/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── start.sh                        # Startup script
├── data/                          # JSON database
│   ├── admin.json                 # Admin credentials
│   ├── departments.json           # Department data
│   ├── doctors.json               # Doctor profiles
│   └── appointments.json          # Appointment records
├── templates/
│   ├── base.html                  # Base template
│   ├── public/                    # Public pages
│   │   ├── home.html
│   │   ├── about.html
│   │   ├── departments.html
│   │   ├── department_detail.html
│   │   ├── doctors.html
│   │   ├── doctor_detail.html
│   │   ├── book_appointment.html
│   │   ├── contact.html
│   │   └── emergency.html
│   └── admin/                     # Admin pages
│       ├── base.html
│       ├── login.html
│       ├── dashboard.html
│       ├── appointments.html
│       ├── doctors.html
│       ├── add_doctor.html
│       ├── edit_doctor.html
│       ├── departments.html
│       ├── add_department.html
│       └── edit_department.html
└── static/
    ├── css/
    ├── js/
    └── images/
```

## 🔧 Installation & Setup

1. **Install Dependencies**:
```bash
cd hospital
pip install -r requirements.txt
```

2. **Run the Application**:
```bash
python3 app.py
```

3. **Access the Website**:
- Public Website: http://localhost:5500/
- Admin Panel: http://localhost:5500/admin/login

## 🔐 Admin Credentials

- **Username**: Admin
- **Password**: Admin123

## 📊 JSON Data Structure

### Appointments (appointments.json)
```json
{
  "id": 1,
  "patient_name": "John Doe",
  "patient_email": "john@example.com",
  "patient_phone": "+91-9876543210",
  "patient_age": "35",
  "department": "Cardiology",
  "doctor": "Dr. Rajesh Kumar",
  "appointment_date": "2024-12-20",
  "appointment_time": "10:00 AM",
  "reason": "Regular checkup",
  "status": "Pending",
  "created_at": "2024-12-01 10:30:00"
}
```

### Doctors (doctors.json)
```json
{
  "id": 1,
  "name": "Dr. Rajesh Kumar",
  "specialization": "Cardiology",
  "qualification": "MBBS, MD, DM (Cardiology)",
  "experience": "15 years",
  "image": "https://...",
  "availability": "Mon-Sat: 9:00 AM - 5:00 PM",
  "phone": "+91-9876543210",
  "email": "doctor@trinity.com"
}
```

### Departments (departments.json)
```json
{
  "id": 1,
  "name": "Cardiology",
  "description": "Our Cardiology department offers...",
  "services": ["ECG", "Angioplasty", "Heart Failure Management"],
  "image": "https://...",
  "icon": "fa-heart-pulse"
}
```

## 🔒 Security Features

- Password hashing using Werkzeug's scrypt
- Flask session-based authentication
- Protected admin routes with login_required decorator
- Input validation on forms
- Secure JSON file handling

## 🎯 Key Features

1. **Appointment System**:
   - Select department → Select doctor (dynamic loading)
   - Choose date and time
   - Patient information form
   - Status tracking (Pending/Confirmed/Completed/Cancelled)

2. **Dynamic Content**:
   - API endpoint for doctors by specialization
   - Real-time doctor filtering based on department
   - Responsive navigation with mobile menu

3. **Admin Controls**:
   - Full CRUD operations for doctors and departments
   - Appointment status management
   - Dashboard with real-time statistics

## 🌟 Production Ready

- Clean, modular code structure
- Scalable JSON architecture (ready for MySQL migration)
- Professional error handling
- Responsive design for all devices
- SEO-friendly structure
- Fast loading with CDN resources

## 📱 Pages Overview

### Public Pages
1. **Home** - Hero section, features, departments preview, doctors showcase
2. **About** - Hospital story, values, facilities
3. **Departments** - All 15 departments with images and descriptions
4. **Department Detail** - Services, specialists, appointment booking
5. **Doctors** - All doctors with profiles
6. **Doctor Detail** - Qualification, experience, contact info
7. **Book Appointment** - Multi-step booking form
8. **Contact** - Address, phone, email, contact form
9. **Emergency** - 24/7 services, when to call emergency

### Admin Pages
1. **Login** - Secure authentication
2. **Dashboard** - Statistics and recent appointments
3. **Appointments** - View, filter, and manage all appointments
4. **Doctors** - List, add, edit, delete doctors
5. **Departments** - List, add, edit, delete departments

## 🚀 Future Enhancements

Ready for:
- Patient login system
- Medical report downloads
- MySQL database migration
- SMS/Email notifications
- Online payment integration
- Prescription management
- Lab results portal

## 📞 Support

For any queries or support, contact:
- Email: info@trinityneuro.com
- Phone: +91-1800-123-4567
- Emergency: +91-1800-911-911

## 📝 License

© 2024 Trinity Neuro & Multispeciality Hospital. All rights reserved.

---

**Built with ❤️ for healthcare excellence**
