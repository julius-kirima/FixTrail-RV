
# FixTrail Backend

A Python command-line maintenance management application for tracking
facility faults, managing technicians and monitoring repair progress.

## Features

- Register administrators, students and technicians.
- Manage facilities.
- Submit and track fault reports.
- Assign multiple technicians to fault reports.
- Update report statuses.
- Save and retrieve application data using JSON.

## OOP Concepts

- Inheritance: Admin, Student and Technician inherit from User.
- Encapsulation: Model attributes are managed through properties.
- One-to-Many: One Facility can have multiple Fault Reports.
- Many-to-Many: Technicians and Fault Reports are connected through
  the Assignment bridge class.

## Project Structure

- models/: Application classes.
- management.py: Business logic and relationships.
- storage.py: JSON persistence.
- cli.py: Command-line interface.
- main.py: Application entry point.
- data/: JSON storage.

## Setup

Install Pipenv if it is not already installed:

    pip install pipenv

Install the project environment:

    pipenv install

## Run

    pipenv run python main.py

Application data is stored in data/fixtrail.json.
