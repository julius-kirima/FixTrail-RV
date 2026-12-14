
from .user import User


class Technician(User):
    def __init__(self, user_id, name, email, skills=None):
        super().__init__(user_id, name, email)
        self.skills = skills or []

    @property
    def skills(self):
        return self._skills.copy()

    @skills.setter
    def skills(self, value):
        if not isinstance(value, list):
            raise ValueError("Skills must be a list.")
        self._skills = value.copy()

    def update_status(self, fault_report, new_status):
        fault_report.status = new_status
        return fault_report

    def to_dict(self):
        data = super().to_dict()
        data["skills"] = self.skills
        return data
