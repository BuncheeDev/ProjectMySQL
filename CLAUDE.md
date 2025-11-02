# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Flask web application project that connects to a local MySQL database. The project implements CRUD operations (Create, Read, Update, Delete) for managing student records and provides functionality to list all 200 dummy student records in the database.

## Database Configuration

The project uses MySQL with the following default configuration:
- **Host**: localhost
- **User**: root
- **Password**: (empty string)
- **Port**: 3306
- **Database**: Student data with 200 records

## Development Setup

### Prerequisites
- Python 3.x
- MySQL Server running locally on port 3306
- Flask framework
- MySQL connector library (likely `mysql-connector-python` or `PyMySQL`)

### Common Commands

**Install dependencies** (when requirements.txt exists):
```bash
pip install -r requirements.txt
```

**Run the Flask application**:
```bash
python app.py
# or
flask run
```

**Run Flask in development mode** (with auto-reload):
```bash
set FLASK_ENV=development  # Windows
export FLASK_ENV=development  # Linux/Mac
flask run
```

## Architecture Notes

### Database Connection
- The application connects to a local MySQL instance
- Connection parameters are configured for root user with no password
- Ensure MySQL service is running before starting the application

### Project Structure (Expected)
This project follows a typical Flask + MySQL architecture:
- Flask application serves as the web server
- MySQL database stores student records (200 dummy entries)
- Database connection should be properly managed (connection pooling recommended)

### CRUD Operations
The application implements full CRUD functionality for student data:
- **Create**: Add new student records to the database
- **Read**: Retrieve and list all 200 student records
- **Update**: Modify existing student information
- **Delete**: Remove student records from the database

## Development Considerations

- Database credentials are currently set to default values (root with no password) - suitable for local development only
- When creating database code, use parameterized queries to prevent SQL injection
- Implement proper connection handling with try-except blocks and ensure connections are closed after use
- Consider using Flask-SQLAlchemy or similar ORM for database operations
