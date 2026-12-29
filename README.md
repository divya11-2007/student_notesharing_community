
# Student Notes Sharing Community

A Django + MySQL website for students to upload, find, download, bookmark and review study notes, and discuss academic questions.

## Included modules
- Student registration, login, logout and profile
- PDF notes upload (10 MB limit), listing, search and download
- Department and semester filters
- Bookmarks and ratings/reviews
- Discussion forum and replies
- Django admin for managing users, notes and discussions

## Setup (Windows / VS Code)

1. Install Python 3 and MySQL.
2. Create a MySQL database:
   ```sql
   CREATE DATABASE student_notes_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```
3. Open this project folder in VS Code terminal.
4. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
5. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
6. If your MySQL username/password differ from the defaults, set environment variables before running:
   ```powershell
   $env:DB_NAME="student_notes_db"
   $env:DB_USER="root"
   $env:DB_PASSWORD="your_mysql_password"
   $env:DB_HOST="127.0.0.1"
   $env:DB_PORT="3306"
   ```
7. Create database tables:
   ```bash
   python manage.py makemigrations accounts notes community
   python manage.py migrate
   ```
8. Create an admin account:
   ```bash
   python manage.py createsuperuser
   ```
9. Start the website:
   ```bash
   python manage.py runserver
   ```
10. Open http://127.0.0.1:8000/

## Admin
Open http://127.0.0.1:8000/admin/ and sign in with the superuser account.

## Important notes before public deployment
- Set a strong DJANGO_SECRET_KEY and set DJANGO_DEBUG=0.
- Configure ALLOWED_HOSTS for the real domain.
- Use HTTPS and a production web server.
- Add malware scanning and stricter file-content inspection before accepting public uploads.
- This starter uses Django's session authentication and built-in password hashing.
- Keep database credentials out of GitHub.
# student_notesharing_community
