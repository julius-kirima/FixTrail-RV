# One-to-many relationship => one facility has many FaultReports

class Facility:
    def __init__(self, facility_id, name, location, report_ids=None):
        self._facility_id = facility_id
        self.name = name
        self.location = location
        self._report_ids = report_ids or []

    @property
    def facility_id(self):
        return self._facility_id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Facility name cannot be empty.")
        self._name = value.strip()

    @property
    def location(self):
        return self._location

    @location.setter
    def location(self, value):
        if not value.strip():
            raise ValueError("Location cannot be empty.")
        self._location = value.strip()

    @property
    def report_ids(self):
        return self._report_ids.copy()

    def add_report(self, report_id):
        if report_id not in self._report_ids:
            self._report_ids.append(report_id)

    def remove_report(self, report_id):
        if report_id in self._report_ids:
            self._report_ids.remove(report_id)

    def to_dict(self):
        return {
            "facility_id": self.facility_id,
            "name": self.name,
            "location": self.location,
            "report_ids": self.report_ids
        }
