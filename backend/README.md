# FixTrail Backend

The FixTrail backend is a Python-based Object-Oriented Programming (OOP) application for managing facility maintenance, fault reports, users, and technician assignments through a command-line interface.

## Features

- Register administrators, students, and technicians.
- Add and manage facilities.
- Submit fault reports.
- Retrieve fault reports.
- Assign technicians to fault reports.
- Update report statuses.
- Delete fault reports.
- Remove technician assignments.
- Persist application records using JSON.
- Log application errors.

## Object-Oriented Programming Concepts

### 1. Inheritance
The `Admin`, `Student`, and `Technician` classes inherit shared attributes and methods from the base `User` class.

### 2. Encapsulation
Model attributes are managed using properties and validation methods.

### 3. One-to-Many Relationship
One `Facility` can have multiple `FaultReport` records.

### 4. Many-to-Many Relationship
Technicians can be assigned to multiple fault reports. The `Assignment` class connects technicians and reports.

## Technologies Used

- Python 3.12
- Object-Oriented Programming
- JSON
- Pipenv

## Project Structure

```text
backend/
├── data/
│   └── fixtrail.json
├── error_logs/
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── admin.py
│   ├── student.py
│   ├── technician.py
│   ├── facility.py
│   ├── fault_report.py
│   └── assignment.py
├── .gitignore
├── Pipfile
├── cli.py
├── error_logger.py
├── main.py
├── management.py
└── storage.py
```

## Installation and Setup

Navigate to the backend directory:

```bash
cd backend
```

Install Pipenv if it is not already installed:

```bash
pip install pipenv
```

Create the project environment and install dependencies:

```bash
pipenv install
```

## Running the Application

Start the FixTrail command-line application:

```bash
pipenv run python main.py
```

## Data Persistence

Application data is stored in:

```text
data/fixtrail.json
```

The storage module loads and saves application records using JSON serialization.

## Error Logging

Application errors are recorded in the `error_logs/` directory to support debugging and error tracking.

## Project Purpose

The backend provides the core management functionality of FixTrail, including user management, facility management, fault reporting, technician assignments, and maintenance status updates.