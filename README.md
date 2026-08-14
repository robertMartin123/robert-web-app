# Robert Web App

A full-stack construction cost estimator built with **FastAPI**, **SQLite**, **HTML**, **CSS**, and **JavaScript**.

The application allows users to estimate construction project costs based on project type and surface area. It also provides an administrative interface for managing service rates stored in a SQLite database.

## Screenshot

### Construction Cost Estimator

![Construction Cost Estimator](docs/images/estimator.png)

*Estimate project costs by selecting a service type and entering the project surface area.*

### Administration Portal

![Administration Portal](docs/images/admin.png)

*Manage service types and pricing stored in the SQLite database.*


## Architecture

- FastAPI backend exposing REST endpoints
- SQLite database for persistent service pricing
- Static HTML/CSS/JavaScript frontend communicating through the API

## Features

- Estimate project costs based on service type and surface area
- Dynamic pricing stored in SQLite
- Administrative portal for managing services
- REST API built with FastAPI
- Responsive multi-page frontend
- Centralized styling

## Technology Stack

- Python 3
- FastAPI
- SQLite
- HTML5
- CSS3
- JavaScript (Fetch API)

## Project Structure

```text
robert_web_app/
├── backend/
│   ├── main.py
│   ├── database.py
│   └── estimator_logic.py
├── frontend/
│   ├── index.html
│   ├── admin.html
│   ├── styles.css
│   └── script.js
├── .gitignore
├── requirements.txt
├── CHANGELOG.md
├── README.md
└── construction.db
```

> **Note:** The repository includes a pre-populated SQLite database (`construction.db`) with sample service rates so the application can be run immediately after cloning.

## Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
```

**macOS/Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Start the FastAPI development server:

```bash
python -m uvicorn backend.main:app --reload
```

Then open the frontend pages in your browser:

- `frontend/index.html`
- `frontend/admin.html`

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/services` | Retrieve available services |
| POST | `/calculate` | Calculate a project estimate |
| POST | `/services` | Add or update a service |
| DELETE | `/services/{project_type}` | Delete a service |

## Version

Current release: **v0.6.1**

See `CHANGELOG.md` for release history.