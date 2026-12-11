
# Changelog

All notable changes to this project will be documented in this file.

## [0.7.0] - 2026-08-16

### Added
- Added an administrator login page.
- Added login, logout, and session-status API endpoints.
- Added session-based authentication using Starlette SessionMiddleware.
- Added environment-based configuration for administrator credentials and session security.
- Mounted the frontend as static files through FastAPI.

### Security
- Protected service creation, modification, and deletion endpoints against unauthenticated access.
- Added session-based administrator authentication.

## [0.6.1] - 2026-07-29

### Changed
- Moved shared frontend styles into `frontend/css/styles.css`.
- Removed duplicated HTML and CSS from `index.html` and `admin.html`.
- Standardized the navigation bar across all frontend pages.

## [0.6.0] - 2026-07-28

### Added
- Created `admin.html` for service management.
- Added `POST /services` endpoint to create or update services.
- Added `DELETE /services/{project_type}` endpoint to remove services.
- Added a shared navigation bar across frontend pages.

### Fixed
- Corrected SQLite table references for service management.
- Fixed service creation and deletion workflow.
