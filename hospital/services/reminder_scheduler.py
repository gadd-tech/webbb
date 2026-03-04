"""
Appointment Reminder Scheduler
Schedules SMS reminders 2 hours before appointments using APScheduler
"""
import os
import json
import logging
from datetime import datetime, timedelta
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.jobstores.sqlalchemy import SQLAlchemyJobStore
from apscheduler.triggers.date import DateTrigger

logger = logging.getLogger(__name__)

class ReminderScheduler:
    def __init__(self):
        """Initialize APScheduler with SQLite job store for persistence"""
        jobstores = {
            'default': SQLAlchemyJobStore(url='sqlite:///data/reminders.db')
        }
        
        self.scheduler = BackgroundScheduler(
            jobstores=jobstores,
            job_defaults={
                'coalesce': True,  # Combine missed executions
                'max_instances': 1,  # Prevent duplicate reminders
                'misfire_grace_time': 300  # 5 minutes grace period
            }
        )
        
        try:
            self.scheduler.start()
            logger.info("Reminder scheduler started successfully")
        except Exception as e:
            logger.error(f"Failed to start scheduler: {str(e)}")
    
    def schedule_reminder(self, appointment_data):
        """
        Schedule SMS reminder 2 hours before appointment
        
        Args:
            appointment_data (dict): Appointment details with date and time
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            # Parse appointment date and time
            appointment_date_str = appointment_data.get('appointment_date')
            appointment_time_str = appointment_data.get('appointment_time')
            appointment_id = appointment_data.get('id')
            
            if not all([appointment_date_str, appointment_time_str, appointment_id]):
                return False, "Missing appointment date/time/id"
            
            # Combine date and time
            datetime_str = f"{appointment_date_str} {appointment_time_str}"
            
            # Try multiple date formats
            appointment_datetime = None
            formats = [
                '%Y-%m-%d %I:%M %p',  # 2024-12-30 10:00 AM
                '%Y-%m-%d %H:%M',     # 2024-12-30 10:00
                '%d %B %Y %I:%M %p',  # 30 December 2024 10:00 AM
            ]
            
            for fmt in formats:
                try:
                    appointment_datetime = datetime.strptime(datetime_str, fmt)
                    break
                except ValueError:
                    continue
            
            if not appointment_datetime:
                logger.warning(f"Could not parse datetime: {datetime_str}")
                return False, f"Invalid date/time format: {datetime_str}"
            
            # Calculate reminder time (2 hours before)
            reminder_time = appointment_datetime - timedelta(hours=2)
            
            # Don't schedule if reminder time is in the past
            if reminder_time < datetime.now():
                logger.warning(f"Reminder time is in the past for appointment #{appointment_id}")
                return False, "Reminder time is in the past"
            
            # Create unique job ID to prevent duplicates
            job_id = f"reminder_{appointment_id}"
            
            # Remove existing job if any
            try:
                self.scheduler.remove_job(job_id)
            except:
                pass
            
            # Schedule the reminder
            self.scheduler.add_job(
                func=self._send_reminder,
                trigger=DateTrigger(run_date=reminder_time),
                args=[appointment_data],
                id=job_id,
                name=f"Reminder for appointment #{appointment_id}",
                replace_existing=True
            )
            
            logger.info(f"Reminder scheduled for {reminder_time} (appointment #{appointment_id})")
            return True, f"Reminder scheduled for {reminder_time.strftime('%Y-%m-%d %I:%M %p')}"
            
        except Exception as e:
            error_msg = f"Failed to schedule reminder: {str(e)}"
            logger.error(error_msg)
            return False, error_msg
    
    def _send_reminder(self, appointment_data):
        """
        Internal method to send the reminder
        Called by scheduler at the scheduled time
        
        Args:
            appointment_data (dict): Appointment details
        """
        try:
            # Import here to avoid circular import and serialization issues
            from .sms_service import sms_service
            
            logger.info(f"Sending reminder for appointment #{appointment_data.get('id')}")
            success, message = sms_service.send_appointment_reminder(appointment_data)
            
            if success:
                logger.info(f"Reminder sent successfully: {message}")
            else:
                logger.error(f"Reminder failed: {message}")
                
        except Exception as e:
            logger.error(f"Error in reminder execution: {str(e)}")
    
    def cancel_reminder(self, appointment_id):
        """
        Cancel a scheduled reminder
        
        Args:
            appointment_id (int): Appointment ID
            
        Returns:
            bool: Success status
        """
        try:
            job_id = f"reminder_{appointment_id}"
            self.scheduler.remove_job(job_id)
            logger.info(f"Reminder cancelled for appointment #{appointment_id}")
            return True
        except Exception as e:
            logger.warning(f"Could not cancel reminder: {str(e)}")
            return False
    
    def get_scheduled_jobs(self):
        """Get list of all scheduled reminder jobs"""
        jobs = self.scheduler.get_jobs()
        return [(job.id, job.next_run_time) for job in jobs]
    
    def shutdown(self):
        """Shutdown scheduler gracefully"""
        try:
            self.scheduler.shutdown(wait=False)
            logger.info("Scheduler shutdown successfully")
        except Exception as e:
            logger.error(f"Error shutting down scheduler: {str(e)}")


# Create singleton instance
reminder_scheduler = ReminderScheduler()
