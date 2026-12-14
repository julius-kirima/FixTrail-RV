
from datetime import datetime
from .user import User
from .fault_report import FaultReport


class Student(User):
    def __init__(self, user_id, name, email, department):
        super().__init__(user_id, name, email)
        self.department = department

    @property
    def department(self):
        return self._department

    @department.setter
    def department(self, value):
        if not value.strip():
            raise ValueError("Department cannot be empty.")
        self._department = value.strip()

    def report_fault(self, report_id, facility_id, title, description):
        return FaultReport(
            report_id=report_id,
            facility_id=facility_id,
            student_id=self.user_id,
            title=title,
            description=description,
            status="Pending",
            created_date=datetime.now().isoformat(timespec="seconds")
        )

    def to_dict(self):
        data = super().to_dict()
        data["department"] = self.department
        return data
