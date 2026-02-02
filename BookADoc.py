from appointments import Appointments

class BookADoc(Appointments):
    def __init__(self, patient_name, doctor_name, appointment_date, email, phone):
        self.patient_name = patient_name
        self.doctor_name = doctor_name
        self.appointment_date = appointment_date
        self.email = email
        self.phone = phone

    def schedule(self):
        return (f"Appointment scheduled for {self.patient_name} with Dr. {self.doctor_name} "
                f"on {self.appointment_date}. Contact: {self.email}, {self.phone}") 
    
    def cancel(self):
        return (f"Appointment for {self.patient_name} with Dr. {self.doctor_name} on "
                f"{self.appointment_date} has been canceled.")
    
    def reschedule(self, new_date):
        old_date = self.appointment_date
        self.appointment_date = new_date
        return (f"Appointment for {self.patient_name} with Dr. {self.doctor_name} has been "
                f"rescheduled from {old_date} to {new_date}.")
    
    def get_info(self, reason ):
        self.reason = reason
        return {
            "patient_name": self.patient_name,
            "doctor_name": self.doctor_name,
            "appointment_date": self.appointment_date,
            "email": self.email,
            "phone": self.phone,
            "reason": self.reason
        }
    
    