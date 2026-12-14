
from datetime import datetime


class Assignment:
    def __init__(
        self, assignment_id, technician_id, report_id, assigned_date=None
    ):
        self._assignment_id = assignment_id
        self._technician_id = technician_id
        self._report_id = report_id
        self.assigned_date = assigned_date or datetime.now().isoformat(
            timespec="seconds"
        )

    @property
    def assignment_id(self):
        return self._assignment_id

    @property
    def technician_id(self):
        return self._technician_id

    @property
    def report_id(self):
        return self._report_id

    @property
    def assigned_date(self):
        return self._assigned_date

    @assigned_date.setter
    def assigned_date(self, value):
        if not value:
            raise ValueError("Assignment date is required.")
        self._assigned_date = value

    def remove_assignment(self):
        return True

    def to_dict(self):
        return {
            "assignment_id": self.assignment_id,
            "technician_id": self.technician_id,
            "report_id": self.report_id,
            "assigned_date": self.assigned_date
        }
