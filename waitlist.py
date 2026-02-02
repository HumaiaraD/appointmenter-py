from appointments import Appointments

class Waitlist(Appointments):
    def __init__(self, patient_name, doctor_name, requested_date, email, phone):
        self.patient_name = patient_name
        self.doctor_name = doctor_name
        self.requested_date = requested_date
        self.email = email
        self.phone = phone

    def schedule(self):
        return (f"{self.patient_name} has been added to the waitlist for Dr. {self.doctor_name} "
                f"on {self.requested_date}. Contact: {self.email}, {self.phone}") 
    
    def cancel(self):
        return (f"{self.patient_name} has been removed from the waitlist for Dr. {self.doctor_name} "
                f"on {self.requested_date}.")
    
    def reschedule(self, new_date):
        old_date = self.requested_date
        self.requested_date = new_date
        return (f"{self.patient_name}'s waitlist request for Dr. {self.doctor_name} has been "
                f"rescheduled from {old_date} to {new_date}.")
    
    def get_info(self):
        return {
            "patient_name": self.patient_name,
            "doctor_name": self.doctor_name,
            "requested_date": self.requested_date,
            "email": self.email,
            "phone": self.phone
        }