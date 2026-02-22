# Resume Automation

A Django-based resume automation system.

## Prerequisites

- Python 3.12+
- PostgreSQL 12+
- pip (Python package manager)

## Setup Instructions

### 1. Virtual Environment Setup

Create and activate a virtual environment:

```bash
# Using venv (recommended)
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
# venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment Variables

Create a `.env` file in the project root (copy from `.env.example` if available):

```bash
# Django Settings
SECRET_KEY=your-secret-key-here-change-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database Configuration (PostgreSQL)
DB_NAME=resume_automation
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432

# Logging
LOG_LEVEL=INFO
DB_LOG_LEVEL=WARNING

# CORS Settings
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000
```

**Important:** Never commit the `.env` file to version control. It's already included in `.gitignore`.

### 4. PostgreSQL Database Setup

1. Install PostgreSQL if not already installed:
   ```bash
   # macOS (using Homebrew)
   brew install postgresql
   brew services start postgresql

   # Ubuntu/Debian
   sudo apt-get install postgresql postgresql-contrib
   sudo systemctl start postgresql
   ```

2. Create a database:
   ```bash
   # Connect to PostgreSQL
   psql postgres

   # Create database
   CREATE DATABASE resume_automation;

   # Create user (optional, if not using default postgres user)
   CREATE USER your_username WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE resume_automation TO your_username;
   \q
   ```

3. Update `.env` file with your database credentials.

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 7. Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

## Project Structure

```
resume_automation/
├── data_ingestion/      # Main application
├── resume_automation/   # Project settings
├── manage.py           # Django management script
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (not in git)
└── README.md          # This file
```

## Logging

Logs are configured to write to:
- Console output (for development)
- `logs/django.log` - General application logs
- `logs/django_errors.log` - Error logs only

Log levels can be configured via environment variables:
- `LOG_LEVEL`: General log level (default: INFO)
- `DB_LOG_LEVEL`: Database query log level (default: WARNING)

## API Documentation

The project uses Django REST Framework. API endpoints will be available once configured.

## Development Best Practices

1. **Always use virtual environment** - Never install packages globally
2. **Environment variables** - Use `.env` file for all sensitive configuration
3. **Database migrations** - Always create migrations for model changes
4. **Code formatting** - Follow PEP 8 style guide
5. **Testing** - Write tests for new features
6. **Logging** - Use appropriate log levels (DEBUG, INFO, WARNING, ERROR)

## Security Notes

- Never commit `.env` file or `SECRET_KEY` to version control
- In production, set `DEBUG=False`
- Use strong `SECRET_KEY` in production
- Configure `ALLOWED_HOSTS` properly for production
- Enable HTTPS in production (SSL/TLS certificates)

## Troubleshooting

### Database Connection Issues

- Verify PostgreSQL is running: `pg_isready` or `psql -U postgres`
- Check database credentials in `.env`
- Ensure database exists: `psql -U postgres -l`

### Import Errors

- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

### Logs Directory

If you encounter permission errors with logs, ensure the `logs/` directory exists and has write permissions:
```bash
mkdir -p logs
chmod 755 logs
```
