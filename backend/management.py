
from uuid import uuid4

from models import Admin, Student, Technician, Facility, FaultReport, Assignment
from storage import load_data, save_data


class FixTrailManager:
    def __init__(self):
        self.admins = []
        self.students = []
        self.technicians = []
        self.facilities = []
        self.fault_reports = []
        self.assignments = []
        self.load()

    def generate_id(self, prefix):
        return f"{prefix}-{uuid4().hex[:8].upper()}"

    def load(self):
        data = load_data()

        self.admins = [Admin(**item) for item in data.get("admins", [])]
        self.students = [Student(**item) for item in data.get("students", [])]
        self.technicians = [Technician(**item) for item in data.get("technicians", [])]
        self.facilities = [
            Facility(item["facility_id"], item["name"], item["location"],
                     item.get("report_ids", []))
            for item in data.get("facilities", [])
        ]
        self.fault_reports = [
            FaultReport(
                item["report_id"], item["facility_id"], item["student_id"],
                item["title"], item["description"], item["status"],
                item["created_date"]
            )
            for item in data.get("fault_reports", [])
        ]
        self.assignments = [
            Assignment(**item) for item in data.get("assignments", [])
        ]

    def save(self):
        data = {
            name: [item.to_dict() for item in getattr(self, name)]
            for name in ("admins", "students", "technicians", "facilities",
                         "fault_reports", "assignments")
        }
        save_data(data)

    def add_admin(self, name, email, permissions=None):
        admin = Admin(self.generate_id("USR"), name, email, permissions)
        self.admins.append(admin)
        self.save()
        return admin

    def add_student(self, name, email, department):
        student = Student(self.generate_id("USR"), name, email, department)
        self.students.append(student)
        self.save()
        return student

    def add_technician(self, name, email, skills=None):
        technician = Technician(self.generate_id("USR"), name, email, skills)
        self.technicians.append(technician)
        self.save()
        return technician

    def add_facility(self, name, location):
        facility = Facility(self.generate_id("FAC"), name, location)
        self.facilities.append(facility)
        self.save()
        return facility

    def create_report(self, student_name, facility_name, title, description):
        student = next(
            (s for s in self.students if s.name.lower() == student_name.lower()),
            None
        )
        facility = next(
            (f for f in self.facilities if f.name.lower() == facility_name.lower()),
            None
        )

        if not student:
            raise ValueError("Student not found.")
        if not facility:
            raise ValueError("Facility not found.")

        report = student.report_fault(
            self.generate_id("RPT"), facility.facility_id, title, description
        )
        self.fault_reports.append(report)
        facility.add_report(report.report_id)
        self.save()
        return report

    def assign_technician(self, technician_id, report_id):
        technician = next(
            (t for t in self.technicians if t.user_id == technician_id), None
        )
        report = self.get_report(report_id)

        if not technician:
            raise ValueError("Technician not found.")
        if any(a.technician_id == technician_id and a.report_id == report_id
               for a in self.assignments):
            raise ValueError("Technician is already assigned to this report.")

        assignment = Assignment(
            self.generate_id("ASN"), technician_id, report_id
        )
        self.assignments.append(assignment)
        self.save()
        return assignment

    def get_report(self, report_id):
        report = next(
            (r for r in self.fault_reports if r.report_id == report_id), None
        )
        if not report:
            raise ValueError("Fault report not found.")
        return report

    def update_report_status(self, report_id, status):
        report = self.get_report(report_id)
        report.update_status(status)
        self.save()
        return report

    def delete_report(self, report_id):
        report = self.get_report(report_id)
        self.fault_reports.remove(report)

        facility = next(
            (f for f in self.facilities if f.facility_id == report.facility_id),
            None
        )
        if facility:
            facility.remove_report(report_id)

        self.assignments = [
            a for a in self.assignments if a.report_id != report_id
        ]
        self.save()

    def remove_assignment(self, assignment_id):
        assignment = next(
            (a for a in self.assignments if a.assignment_id == assignment_id),
            None
        )
        if not assignment:
            raise ValueError("Assignment not found.")

        self.assignments.remove(assignment)
        self.save()

    def get_assignments_for_technician(self, technician_id):
        return [a for a in self.assignments if a.technician_id == technician_id]

    def get_assignments_for_report(self, report_id):
        return [a for a in self.assignments if a.report_id == report_id]
