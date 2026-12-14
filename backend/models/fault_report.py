
from datetime import datetime
from .assignment import Assignment


class FaultReport:
    VALID_STATUSES = ["Pending", "In Progress", "Resolved"]

    def __init__(
        self, report_id, facility_id, student_id, title,
        description, status="Pending", created_date=None
    ):
        self._report_id = report_id
        self._facility_id = facility_id
        self._student_id = student_id
        self.title = title
        self.description = description
        self.status = status
        self.created_date = created_date or datetime.now().isoformat(
            timespec="seconds"
        )

    @property
    def report_id(self):
        return self._report_id

    @property
    def facility_id(self):
        return self._facility_id

    @property
    def student_id(self):
        return self._student_id

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value.strip():
            raise ValueError("Report title cannot be empty.")
        self._title = value.strip()

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if len(value.strip()) < 10:
            raise ValueError("Description must have at least 10 characters.")
        self._description = value.strip()

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in self.VALID_STATUSES:
            raise ValueError("Invalid report status.")
        self._status = value

    def update_status(self, new_status):
        self.status = new_status

    def assign_technician(self, assignment_id, technician_id):
        return Assignment(
            assignment_id,
            technician_id,
            self.report_id
        )

    def to_dict(self):
        return {
            "report_id": self.report_id,
            "facility_id": self.facility_id,
            "student_id": self.student_id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_date": self.created_date
        }
