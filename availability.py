from appointments import Appointments
from abc import ABC
from datetime import datetime
class Availability(Appointments, ABC):
    def __init__(self, doctor_name, available_dates):
        self.doctor_name = doctor_name
        self.available_dates = available_dates  # List of available dates

    def schedule(self, patient_name, appointment_date, email, phone) -> str:
        if appointment_date in self.available_dates:
            self.available_dates.remove(appointment_date)
            return (f"Appointment scheduled for {patient_name} with Dr. {self.doctor_name} "
                    f"on {appointment_date}. Contact: {email}, {phone}")
        else:
            return f"Sorry, Dr. {self.doctor_name} is not available on {appointment_date}."

    def cancel(self, patient_name, appointment_date) -> str:
        self.available_dates.append(appointment_date)
        return (f"Appointment for {patient_name} with Dr. {self.doctor_name} on "
                f"{appointment_date} has been canceled.")

    def reschedule(self, patient_name, old_date, new_date, email, phone) -> str:
        if new_date in self.available_dates:
            self.available_dates.remove(new_date)
            self.available_dates.append(old_date)
            return (f"Appointment for {patient_name} with Dr. {self.doctor_name} has been "
                    f"rescheduled from {old_date} to {new_date}. Contact: {email}, {phone}")
        else:
            return f"Sorry, Dr. {self.doctor_name} is not available on {new_date}."

    def get_info(self) -> dict:
        return {
            "doctor_name": self.doctor_name,
            "available_dates": self.available_dates
        }