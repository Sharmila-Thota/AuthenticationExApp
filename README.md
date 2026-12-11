# AuthenticationExApp

## Project Overview

AuthenticationExApp is a backend application developed using FastAPI and Python. It provides secure user authentication, user management, and student management functionality with database integration.

The application includes JWT-based authentication, password hashing, email integration, and a one-to-many relationship between users and students.

## Features

- User Registration
- User Login
- Password Hashing and Verification
- JWT Token Generation and Authentication
- Protected API Endpoints
- User CRUD Operations
- Student CRUD Operations
- Email Integration
- SQLAlchemy ORM
- User–Student One-to-Many Relationship
- Alembic Database Migrations
- Pydantic Data Validation

## Technologies Used

- Python
- FastAPI
- MySQL
- SQLAlchemy
- Alembic
- Pydantic
- JWT
- Password Hashing
- FastAPI-Mail

## Project Structure

```text
AuthenticationExApp/
│
├── alembic/
│   └── versions/
│
├── users/
│   ├── router.py
│   └── services/
│       ├── user_services.py
│       └── student_service.py
│
├── studentrouters/
│   └── student.py
│
├── utils/
│   ├── database.py
│   ├── email.py
│   ├── helpers.py
│   └── main.py
│
├── models.py
├── schemas.py
├── studentschemas.py
├── alembic.ini
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Sharmila-Thota/AuthenticationExApp.git
```

2. Navigate to the project folder:

```bash
cd AuthenticationExApp
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

```bash
source venv/Scripts/activate
```

5. Install the required project dependencies.

6. Configure the database connection and email settings in the appropriate utility files.

7. Run the FastAPI application:

```bash
python -m uvicorn utils.main:app --reload
```

## API Documentation

After starting the application, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Database

MySQL is used as the database, SQLAlchemy is used for ORM operations, and Alembic is used to manage database migrations.

## Author

**Sharmila Thota**

GitHub: https://github.com/Sharmila-Thota
