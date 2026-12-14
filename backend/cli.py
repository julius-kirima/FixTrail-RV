from models import Admin, Student, Technician, Facility, FaultReport, Assignment
from management import FixTrailManager
from error_logger import log_error


def display_menu():
    print("\n = FIXTRAIL =")
    options = [
        "Register Admin", "Register Student", "Register Technician",
        "Add Facility", "Submit Fault Report", "View Facilities",
        "View Fault Reports", "Assign Technician", "Update Report Status",
        "View Assignments", "Delete Fault Report", "Remove Assignment"
    ]

    for number, option in enumerate(options, 1):
        print(f"{number}. {option}")

    print("0. Exit")
    print("....................")


def run_cli():

    try:
        manager = FixTrailManager()
    except Exception as error:
        log_error(error)
        print(f"Application error: {error}")
        return

    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                name = input("Admin name: ")
                email = input("Admin email: ")
                permissions = input("Permissions (comma separated): ")
                admin = manager.add_admin(
                    name, email,
                    [item.strip() for item in permissions.split(",") if item.strip()]
                )
                print(f"Admin registered: {admin.user_id}")

            elif choice == "2":
                name = input("Student name: ")
                email = input("Student email: ")
                department = input("Department: ")
                student = manager.add_student(name, email, department)
                print(f"Student registered: {student.user_id}")

            elif choice == "3":
                name = input("Technician name: ")
                email = input("Technician email: ")
                skills = input("Skills (comma separated): ")
                technician = manager.add_technician(
                    name, email,
                    [item.strip() for item in skills.split(",") if item.strip()]
                )
                print(f"Technician registered: {technician.user_id}")

            elif choice == "4":
                name = input("Facility name: ")
                location = input("Facility location: ")
                facility = manager.add_facility(name, location)
                print(f"Facility added: {facility.facility_id}")

            elif choice == "5":
                if not manager.students or not manager.facilities:
                    print("Register a student and facility before submitting.")
                    continue

                print("\n--- Registered Students ---")
                for student in manager.students:
                    print(student.name)

                print("\n--- Registered Facilities ---")
                for facility in manager.facilities:
                    print(facility.name)

                student_name = input("\nStudent name: ").strip()
                facility_name = input("Facility name: ").strip()
                title = input("Fault title: ")
                description = input("Fault description: ")

                report = manager.create_report(
                    student_name, facility_name, title, description
                )
                print(f"Report submitted: {report.report_id}")

            elif choice == "6":
                for facility in manager.facilities:
                    print(
                        f"{facility.facility_id} | {facility.name} | "
                        f"{facility.location} | Reports: {len(facility.report_ids)}"
                    )

            elif choice == "7":
                for report in manager.fault_reports:
                    print(
                        f"{report.report_id} | {report.title} | {report.status} | "
                        f"Facility: {report.facility_id} | Student: {report.student_id}"
                    )

            elif choice == "8":
                technician_id = input("Technician ID: ").strip()
                report_id = input("Fault Report ID: ").strip()
                assignment = manager.assign_technician(technician_id, report_id)
                print(f"Assignment created: {assignment.assignment_id}")

            elif choice == "9":
                report_id = input("Fault Report ID: ").strip()
                statuses = {"1": "Pending", "2": "In Progress", "3": "Resolved"}
                print("1. Pending\n2. In Progress\n3. Resolved")
                status_choice = input("Choose status: ").strip()

                if status_choice not in statuses:
                    raise ValueError("Invalid status choice.")

                report = manager.update_report_status(
                    report_id, statuses[status_choice]
                )
                print(f"Report updated: {report.status}")

            elif choice == "10":
                for assignment in manager.assignments:
                    print(
                        f"{assignment.assignment_id} | "
                        f"Technician: {assignment.technician_id} | "
                        f"Report: {assignment.report_id}"
                    )

            elif choice == "11":
                report_id = input("Fault Report ID to delete: ").strip()
                manager.delete_report(report_id)
                print("Fault report deleted.")

            elif choice == "12":
                assignment_id = input("Assignment ID to remove: ").strip()
                manager.remove_assignment(assignment_id)
                print("Assignment removed.")

            elif choice == "0":
                print("Thank you for using FixTrail.")
                break

            else:
                error = ValueError("Invalid menu option selected.")
                log_error(error)
                print(f"Error: {error}")

        except Exception as error:
                log_error(error)
                print(f"Error: {error}")


if __name__ == "__main__":
    run_cli()
