# FixTrail – Shared-Facility Repair Tracking System

FixTrail is a React-based Single Page Application (SPA) designed to simplify fault reporting, tracking, and maintenance management in shared facilities such as computer laboratories, offices, and learning spaces.

## Features

- Submit facility fault reports.
- Generate unique reference numbers for submitted reports.
- Track fault reports using their reference numbers.
- View submitted reports through an admin dashboard.
- Update fault report statuses.
- Delete invalid or duplicate reports.
- Retrieve and manage reports through a REST API.

## Application Requirements

### 1. Landing Page
The application provides a landing page introducing FixTrail and its main features.

### 2. Application Routing
React Router provides the following routes:

- `/` – Landing page.
- `/admin` – Administrator dashboard.
- `/track/:referenceNumber` – Dynamic route for tracking a specific report.

### 3. Reusable Components
The application includes reusable components:

- Header
- Home
- About
- HowItWorks
- ReportFault
- TrackProgress
- WhyChooseFixTrail
- Footer

### 4. Event Handling
React event handlers include:

- `onChange` – Handles controlled form inputs.
- `onSubmit` – Handles fault report submissions.
- `onClick` – Handles user actions such as updating and deleting reports.

### 5. React Hooks
The application uses:

- `useState` – Manages component state.
- `useEffect` – Handles data fetching and side effects.
- `useContext` – Provides shared application state.

### 6. REST API
The application uses the Fetch API to communicate with the backend.

Supported operations include:

- GET – Retrieve fault reports.
- POST – Submit new fault reports.
- PATCH – Update report statuses.
- DELETE – Remove fault reports.

### 7. Responsive Design
Bootstrap and custom CSS are used to support different screen sizes.

## Technologies Used

- React
- JavaScript
- Vite
- React Router
- Bootstrap
- CSS
- JSON Server
- Fetch API

## Project Structure

```text
frontend/
├── public/
├── src/
│   ├── components/
│   │   ├── About.jsx
│   │   ├── Footer.jsx
│   │   ├── Header.jsx
│   │   ├── Home.jsx
│   │   ├── HowItWorks.jsx
│   │   ├── ReportFault.jsx
│   │   ├── TrackProgress.jsx
│   │   └── WhyChooseFixTrail.jsx
│   ├── context/
│   │   └── AppContext.jsx
│   ├── pages/
│   │   ├── AdminDashboard.jsx
│   │   ├── LandingPage.jsx
│   │   └── TrackReport.jsx
│   ├── routes/
│   │   └── AppRoutes.jsx
│   ├── api.js
│   ├── App.css
│   ├── App.jsx
│   ├── index.css
│   └── main.jsx
├── index.html
├── package.json
└── vite.config.js
```

## Installation and Setup

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

## Build

To create a production build:

```bash
npm run build
```

To preview the production build:

```bash
npm run preview
```

## Project Purpose

FixTrail addresses the challenge of managing facility maintenance through informal reports and disconnected communication.

It provides a centralized application for submitting faults, tracking repair progress, and managing maintenance activities.