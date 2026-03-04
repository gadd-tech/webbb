from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
import json
import os
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import logging
from threading import Thread
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import notification services
from services import whatsapp_service, email_service, sms_service, reminder_scheduler

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'trinity-neuro-hospital-secret-key-2024')

DATA_DIR = 'data'

def load_json(filename):
    filepath = os.path.join(DATA_DIR, filename)
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_json(filename, data):
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_logged_in' not in session:
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def home():
    departments = load_json('departments.json')
    doctors = load_json('doctors.json')[:6]
    return render_template('public/home.html', departments=departments[:6], doctors=doctors)

@app.route('/about')
def about():
    return render_template('public/about.html')

@app.route('/departments')
def departments():
    departments_list = load_json('departments.json')
    return render_template('public/departments.html', departments=departments_list)

@app.route('/department/<int:dept_id>')
def department_detail(dept_id):
    departments_list = load_json('departments.json')
    doctors = load_json('doctors.json')
    
    dept = next((d for d in departments_list if d['id'] == dept_id), None)
    if not dept:
        return redirect(url_for('departments'))
    
    dept_doctors = [d for d in doctors if d['specialization'] == dept['name']]
    return render_template('public/department_detail.html', department=dept, doctors=dept_doctors)

@app.route('/doctors')
def doctors():
    doctors_list = load_json('doctors.json')
    return render_template('public/doctors.html', doctors=doctors_list)

@app.route('/doctor/<int:doctor_id>')
def doctor_detail(doctor_id):
    doctors_list = load_json('doctors.json')
    doctor = next((d for d in doctors_list if d['id'] == doctor_id), None)
    if not doctor:
        return redirect(url_for('doctors'))
    return render_template('public/doctor_detail.html', doctor=doctor)

@app.route('/book-appointment', methods=['GET', 'POST'])
def book_appointment():
    if request.method == 'POST':
        appointments = load_json('appointments.json')
        
        new_appointment = {
            'id': len(appointments) + 1,
            'patient_name': request.form.get('patient_name'),
            'patient_email': request.form.get('patient_email'),
            'patient_phone': request.form.get('patient_phone'),
            'patient_age': request.form.get('patient_age'),
            'department': request.form.get('department'),
            'doctor': request.form.get('doctor'),
            'appointment_date': request.form.get('appointment_date'),
            'appointment_time': request.form.get('appointment_time'),
            'reason': request.form.get('reason'),
            'status': 'Pending',
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Save appointment to JSON
        appointments.append(new_appointment)
        save_json('appointments.json', appointments)
        
        # Send all notifications in background thread to avoid blocking
        def send_all_notifications():
            """
            Send 4 immediate notifications + schedule SMS reminder
            1. WhatsApp to Hospital
            2. WhatsApp to Patient
            3. Email to Hospital  
            4. Email to Patient
            5. Schedule SMS reminder (2 hours before)
            """
            try:
                # 1. Send WhatsApp alert to Hospital
                hospital_whatsapp_success, hospital_whatsapp_msg = whatsapp_service.send_hospital_alert(new_appointment)
                if hospital_whatsapp_success:
                    logger.info(f"✅ Hospital WhatsApp alert sent for appointment #{new_appointment['id']}")
                else:
                    logger.warning(f"⚠️ Hospital WhatsApp failed: {hospital_whatsapp_msg}")
                
                # 2. Send WhatsApp confirmation to Patient
                patient_whatsapp_success, patient_whatsapp_msg = whatsapp_service.send_patient_confirmation(new_appointment)
                if patient_whatsapp_success:
                    logger.info(f"✅ Patient WhatsApp confirmation sent for appointment #{new_appointment['id']}")
                else:
                    logger.warning(f"⚠️ Patient WhatsApp failed: {patient_whatsapp_msg}")
                
                # 3. Send Email notification to Hospital
                hospital_email_success, hospital_email_msg = email_service.send_hospital_notification(new_appointment)
                if hospital_email_success:
                    logger.info(f"✅ Hospital email sent for appointment #{new_appointment['id']}")
                else:
                    logger.warning(f"⚠️ Hospital email failed: {hospital_email_msg}")
                
                # 4. Send Email confirmation to Patient
                patient_email_success, patient_email_msg = email_service.send_patient_confirmation(new_appointment)
                if patient_email_success:
                    logger.info(f"✅ Patient email confirmation sent for appointment #{new_appointment['id']}")
                else:
                    logger.warning(f"⚠️ Patient email failed: {patient_email_msg}")
                
                # 5. Schedule SMS reminder (2 hours before appointment)
                reminder_success, reminder_msg = reminder_scheduler.schedule_reminder(new_appointment)
                if reminder_success:
                    logger.info(f"✅ SMS reminder scheduled: {reminder_msg}")
                else:
                    logger.warning(f"⚠️ SMS reminder scheduling failed: {reminder_msg}")
                    
            except Exception as e:
                logger.error(f"❌ Error in notification thread: {str(e)}")
        
        # Start background thread for all notifications
        notification_thread = Thread(target=send_all_notifications)
        notification_thread.daemon = True
        notification_thread.start()
        
        flash('Appointment booked successfully! You will receive confirmation via WhatsApp and Email shortly.', 'success')
        return redirect(url_for('book_appointment'))
    
    departments_list = load_json('departments.json')
    doctors_list = load_json('doctors.json')
    return render_template('public/book_appointment.html', departments=departments_list, doctors=doctors_list)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        flash('Thank you for contacting us! We will get back to you soon.', 'success')
        return redirect(url_for('contact'))
    return render_template('public/contact.html')

@app.route('/emergency')
def emergency():
    return render_template('public/emergency.html')

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        admin_data = load_json('admin.json')
        
        if admin_data and admin_data['username'] == username and check_password_hash(admin_data['password'], password):
            session['admin_logged_in'] = True
            session['admin_username'] = username
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid credentials', 'error')
    
    return render_template('admin/login.html')

@app.route('/admin/logout')
def admin_logout():
    session.clear()
    return redirect(url_for('admin_login'))

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    appointments = load_json('appointments.json')
    doctors = load_json('doctors.json')
    departments = load_json('departments.json')
    
    today = datetime.now().strftime('%Y-%m-%d')
    today_appointments = [a for a in appointments if a.get('appointment_date') == today]
    pending_appointments = [a for a in appointments if a.get('status') == 'Pending']
    
    stats = {
        'total_appointments': len(appointments),
        'today_appointments': len(today_appointments),
        'pending_appointments': len(pending_appointments),
        'total_doctors': len(doctors),
        'total_departments': len(departments)
    }
    
    return render_template('admin/dashboard.html', stats=stats, recent_appointments=appointments[-5:])

@app.route('/admin/appointments')
@login_required
def admin_appointments():
    appointments = load_json('appointments.json')
    status_filter = request.args.get('status', 'all')
    
    if status_filter != 'all':
        appointments = [a for a in appointments if a.get('status') == status_filter]
    
    return render_template('admin/appointments.html', appointments=appointments, current_filter=status_filter)

@app.route('/admin/appointment/update-status/<int:appointment_id>', methods=['POST'])
@login_required
def update_appointment_status(appointment_id):
    appointments = load_json('appointments.json')
    new_status = request.form.get('status')
    
    for appointment in appointments:
        if appointment['id'] == appointment_id:
            appointment['status'] = new_status
            break
    
    save_json('appointments.json', appointments)
    flash('Appointment status updated successfully', 'success')
    return redirect(url_for('admin_appointments'))

@app.route('/admin/doctors')
@login_required
def admin_doctors():
    doctors_list = load_json('doctors.json')
    return render_template('admin/doctors.html', doctors=doctors_list)

@app.route('/admin/doctor/add', methods=['GET', 'POST'])
@login_required
def add_doctor():
    if request.method == 'POST':
        doctors = load_json('doctors.json')
        
        new_doctor = {
            'id': len(doctors) + 1,
            'name': request.form.get('name'),
            'specialization': request.form.get('specialization'),
            'qualification': request.form.get('qualification'),
            'experience': request.form.get('experience'),
            'image': request.form.get('image'),
            'availability': request.form.get('availability'),
            'phone': request.form.get('phone'),
            'email': request.form.get('email')
        }
        
        doctors.append(new_doctor)
        save_json('doctors.json', doctors)
        flash('Doctor added successfully', 'success')
        return redirect(url_for('admin_doctors'))
    
    departments = load_json('departments.json')
    return render_template('admin/add_doctor.html', departments=departments)

@app.route('/admin/doctor/edit/<int:doctor_id>', methods=['GET', 'POST'])
@login_required
def edit_doctor(doctor_id):
    doctors = load_json('doctors.json')
    doctor = next((d for d in doctors if d['id'] == doctor_id), None)
    
    if not doctor:
        return redirect(url_for('admin_doctors'))
    
    if request.method == 'POST':
        doctor['name'] = request.form.get('name')
        doctor['specialization'] = request.form.get('specialization')
        doctor['qualification'] = request.form.get('qualification')
        doctor['experience'] = request.form.get('experience')
        doctor['image'] = request.form.get('image')
        doctor['availability'] = request.form.get('availability')
        doctor['phone'] = request.form.get('phone')
        doctor['email'] = request.form.get('email')
        
        save_json('doctors.json', doctors)
        flash('Doctor updated successfully', 'success')
        return redirect(url_for('admin_doctors'))
    
    departments = load_json('departments.json')
    return render_template('admin/edit_doctor.html', doctor=doctor, departments=departments)

@app.route('/admin/doctor/delete/<int:doctor_id>')
@login_required
def delete_doctor(doctor_id):
    doctors = load_json('doctors.json')
    doctors = [d for d in doctors if d['id'] != doctor_id]
    save_json('doctors.json', doctors)
    flash('Doctor deleted successfully', 'success')
    return redirect(url_for('admin_doctors'))

@app.route('/admin/departments')
@login_required
def admin_departments():
    departments_list = load_json('departments.json')
    return render_template('admin/departments.html', departments=departments_list)

@app.route('/admin/department/add', methods=['GET', 'POST'])
@login_required
def add_department():
    if request.method == 'POST':
        departments = load_json('departments.json')
        
        new_department = {
            'id': len(departments) + 1,
            'name': request.form.get('name'),
            'description': request.form.get('description'),
            'services': request.form.get('services').split(','),
            'image': request.form.get('image'),
            'icon': request.form.get('icon', 'fa-hospital')
        }
        
        departments.append(new_department)
        save_json('departments.json', departments)
        flash('Department added successfully', 'success')
        return redirect(url_for('admin_departments'))
    
    return render_template('admin/add_department.html')

@app.route('/admin/department/edit/<int:dept_id>', methods=['GET', 'POST'])
@login_required
def edit_department(dept_id):
    departments = load_json('departments.json')
    dept = next((d for d in departments if d['id'] == dept_id), None)
    
    if not dept:
        return redirect(url_for('admin_departments'))
    
    if request.method == 'POST':
        dept['name'] = request.form.get('name')
        dept['description'] = request.form.get('description')
        dept['services'] = request.form.get('services').split(',')
        dept['image'] = request.form.get('image')
        dept['icon'] = request.form.get('icon', 'fa-hospital')
        
        save_json('departments.json', departments)
        flash('Department updated successfully', 'success')
        return redirect(url_for('admin_departments'))
    
    dept['services_str'] = ','.join(dept.get('services', []))
    return render_template('admin/edit_department.html', department=dept)

@app.route('/admin/department/delete/<int:dept_id>')
@login_required
def delete_department(dept_id):
    departments = load_json('departments.json')
    departments = [d for d in departments if d['id'] != dept_id]
    save_json('departments.json', departments)
    flash('Department deleted successfully', 'success')
    return redirect(url_for('admin_departments'))

@app.route('/doctors-data/<specialization>')
def get_doctors_by_specialization(specialization):
    doctors = load_json('doctors.json')
    filtered_doctors = [d for d in doctors if d['specialization'] == specialization]
    return jsonify(filtered_doctors)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=False)