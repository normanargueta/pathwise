# Pathwise

A proof-of-concept learning management system built with FastAPI, PostgreSQL, and async/await patterns. This project demonstrates basic user authentication, course management, and enrollment functionality through a REST API.

## Features

- **User Management**: User registration, authentication, and profile management
- **Course Management**: Create, list, and manage courses
- **Enrollment System**: Users can enroll in courses
- **JWT Authentication**: Secure token-based authentication
- **Async Database Operations**: High-performance async database operations with SQLAlchemy
- **Database Migrations**: Alembic for database schema management
- **Comprehensive Testing**: Test suite with pytest and FastAPI TestClient
- **Docker Support**: Containerized deployment ready

## Tech Stack

- **Backend**: FastAPI (Python 3.11+)
- **Database**: PostgreSQL with asyncpg driver
- **ORM**: SQLAlchemy 2.0 with async support
- **Authentication**: JWT tokens with python-jose
- **Password Hashing**: bcrypt via passlib
- **Migrations**: Alembic
- **Testing**: pytest with pytest-asyncio
- **Containerization**: Docker

## Project Structure

```
pathwise/
├── app/
│   ├── api/                 # API route handlers
│   │   ├── auth.py         # Authentication endpoints
│   │   ├── courses.py      # Course management endpoints
│   │   ├── users.py        # User profile endpoints
│   │   └── routes.py       # Main router configuration
│   ├── core/               # Core application components
│   │   └── database.py     # Database configuration
│   ├── dependencies/       # FastAPI dependencies
│   │   ├── auth.py         # Authentication dependencies
│   │   └── db.py           # Database session dependencies
│   ├── models/             # SQLAlchemy models
│   │   ├── user.py         # User model
│   │   ├── course.py       # Course model
│   │   └── enrollment.py   # Enrollment model
│   ├── schemas/            # Pydantic schemas
│   │   ├── user.py         # User schemas
│   │   ├── course.py       # Course schemas
│   │   └── enrollment.py   # Enrollment schemas
│   ├── services/           # Business logic
│   │   └── auth.py         # Authentication services
│   └── utils/              # Utility functions
├── alembic/                # Database migrations
├── tests/                  # Test suite
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── Dockerfile             # Docker configuration
└── alembic.ini            # Alembic configuration
```

## Installation

### Prerequisites

- Python 3.11+
- PostgreSQL
- pip or poetry for dependency management

### Local Development Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd pathwise
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Copy the example environment file and update with your values:
   ```bash
   cp .env.example .env
   ```
   
   Then edit `.env` with your actual database credentials and JWT secret:
   ```env
   DATABASE_URL=postgresql+asyncpg://username:password@localhost:5432/pathwise_db
   SECRET_KEY=your-secret-key-here
   ```

5. **Set up the database**
   ```bash
   # Create the database (if not exists)
   createdb pathwise_db
   
   # Run migrations
   alembic upgrade head
   ```

6. **Run the application**
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

### Docker Setup

1. **Build and run with Docker**
   ```bash
   docker build -t pathwise .
   docker run -p 8000:8000 pathwise
   ```

2. **Using Docker Compose (recommended)**
   Create a `docker-compose.yml` file:
   ```yaml
   version: '3.8'
   services:
     app:
       build: .
       ports:
         - "8000:8000"
       environment:
         - DATABASE_URL=postgresql+asyncpg://postgres:password@db:5432/pathwise
         - JWT_SECRET=your-secret-key
       depends_on:
         - db
     db:
       image: postgres:15
       environment:
         - POSTGRES_DB=pathwise
         - POSTGRES_USER=postgres
         - POSTGRES_PASSWORD=password
       volumes:
         - postgres_data:/var/lib/postgresql/data
   
   volumes:
     postgres_data:
   ```
   
   Then run:
   ```bash
   docker-compose up -d
   ```

## API Documentation

Once the application is running, you can access:

- **Interactive API Docs (Swagger UI)**: http://localhost:8000/docs
- **Alternative API Docs (ReDoc)**: http://localhost:8000/redoc

### Main Endpoints

#### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and get JWT token

#### Users
- `GET /api/users/me` - Get current user profile (requires authentication)

#### Courses
- `GET /api/courses/` - List all courses
- `POST /api/courses/` - Create a new course
- `POST /api/courses/enroll` - Enroll in a course

#### Health Check
- `GET /api/health` - Application health check

### Authentication

The API uses JWT (JSON Web Tokens) for authentication. To access protected endpoints:

1. Register a new user or login to get a token
2. Include the token in the Authorization header:
   ```
   Authorization: Bearer <your-jwt-token>
   ```

## Database

### Models

- **User**: Stores user credentials and profile information
  - `id`: Primary key
  - `email`: Unique email address
  - `hashed_password`: Bcrypt hashed password

- **Course**: Represents educational courses
  - `id`: Primary key
  - `title`: Course title (max 100 characters)
  - `description`: Course description

- **Enrollment**: Links users to courses
  - `id`: Primary key
  - `user_id`: Foreign key to User
  - `course_id`: Foreign key to Course

### Migrations

Database schema is managed with Alembic:

```bash
# Create a new migration
alembic revision --autogenerate -m "Description"

# Apply migrations
alembic upgrade head

# Downgrade migrations
alembic downgrade -1
```

## Testing

Run the test suite:

```bash
# Run all tests
python -m pytest

# Run with coverage
python -m pytest --cov=app

# Run specific test file
python -m pytest tests/test_auth_flow.py

# Run with verbose output
python -m pytest -v
```

### Test Structure

- `tests/test_health.py` - Health check endpoint tests
- `tests/test_auth_flow.py` - Authentication flow integration tests

## Development

### Code Quality

The project follows Python best practices:

- **Type hints**: Use Python type hints for better code documentation
- **Async/await**: Leverage async programming for better performance
- **Pydantic**: Use Pydantic for request/response validation
- **SQLAlchemy 2.0**: Modern SQLAlchemy with async support

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `sqlite+aiosqlite:///./test.db` |
| `JWT_SECRET` | Secret key for JWT token signing | `mysecret` |

### Adding New Features

1. **Create models** in `app/models/`
2. **Define schemas** in `app/schemas/`
3. **Implement business logic** in `app/services/`
4. **Create API endpoints** in `app/api/`
5. **Add tests** in `tests/`
6. **Generate migrations** with Alembic

## Deployment

### Production Considerations

1. **Environment Variables**: Set proper production values for:
   - `DATABASE_URL`
   - `JWT_SECRET` (use a cryptographically secure random key)

2. **Database**: Use a production PostgreSQL instance

3. **HTTPS**: Deploy behind a reverse proxy (nginx) with SSL/TLS

4. **Monitoring**: Consider adding logging and monitoring solutions

### Docker Production

```dockerfile
# Use the provided Dockerfile
# Ensure environment variables are properly set
# Consider using docker-compose for multi-service setup
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For questions or issues, please create an issue in the GitHub repository.
