# Robert Web App

A full-stack construction cost estimator built with **FastAPI**, **SQLite**, **HTML**, **CSS**, and **JavaScript**.

The application allows users to estimate construction project costs based on project type and surface area. It also provides an authenticated administration interface for managing service rates stored in a SQLite database.

## Screenshots

### Construction Cost Estimator

![Construction Cost Estimator](docs/images/estimator.png)

*Estimate project costs by selecting a service type and entering the project surface area.*

### Administration Portal

![Administration Portal](docs/images/admin.png)

*Manage service types and pricing stored in the SQLite database.*

## Architecture

- FastAPI backend exposing REST API endpoints.
- SQLite database for persistent service pricing.
- Static HTML/CSS/JavaScript frontend served by FastAPI.
- Session-based authentication for administrative operations.
- Environment-based configuration for credentials and session security.

## Features

- Estimate project costs based on service type and surface area.
- Dynamic pricing stored in SQLite.
- Administrative login and logout.
- Session-based protection of administrative operations.
- Add, update and delete service rates.
- REST API built with FastAPI.
- Responsive multi-page frontend.
- Centralized frontend styling.

## Technology Stack

- Python 3
- FastAPI
- Uvicorn
- SQLite
- Starlette SessionMiddleware
- python-dotenv
- HTML5
- CSS3
- JavaScript (Fetch API)

## Project Structure

```text
robert_web_app/
├── backend/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   └── estimator_logic.py
├── frontend/
│   ├── css/
│   │   └── styles.css
│   ├── index.html
│   ├── admin.html
│   └── login.html
├── docs/
│   └── images/
├── .env                 # Local configuration; not committed
├── .gitignore
├── requirements.txt
├── CHANGELOG.md
├── README.md
└── construction.db
```

## Configuration

The application reads its configuration from environment variables:

- `ADMIN_USERNAME`
- `ADMIN_PASSWORD`
- `SESSION_SECRET_KEY`

Create a `.env` file in the project root containing these variables before starting the application.

**Important:** Never commit `.env` or expose its credentials. The repository's `.gitignore` excludes this file.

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

From the project root, start the development server:

```bash
python -m uvicorn backend.main:app --reload
```

Open the following URLs in your browser:

- Login: `http://127.0.0.1:8000/frontend/login.html`
- Cost Estimator: `http://127.0.0.1:8000/frontend/index.html`
- Administration: `http://127.0.0.1:8000/frontend/admin.html`
- API documentation: `http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/login` | Authenticate an administrator |
| GET | `/me` | Check the current authenticated session |
| POST | `/logout` | End the current session |
| GET | `/services` | Retrieve available services |
| POST | `/calculate` | Calculate a project estimate |
| POST | `/services` | Add or update a service |
| DELETE | `/services/{project_type}` | Delete a service |

Administrative service modifications require an authenticated session.

## Database

The application uses SQLite to persist service names and rates in `construction.db`.

The database initialization routine creates the services table and inserts default service rates when they do not already exist. Existing records are preserved.

## Version

Current release: **v0.7.0**

See `CHANGELOG.md` for release history.