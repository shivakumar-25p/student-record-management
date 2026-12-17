# Student Record Management System

A Django-based student information dashboard for creating, viewing, editing, searching, and deleting student records.

## Repository

- GitHub: https://github.com/shivakumar-25p/student-record-management
- Application: http://127.0.0.1:8000/
- Django Admin: http://127.0.0.1:8000/admin/

The application and admin links work locally after starting the Django development server.

## Features

- Add, view, edit, and delete students
- Search by student name or roll number
- Student dashboard with summary metrics
- Department and gender charts
- Recent student records
- Top-marks ranking
- CSV export and print-dashboard action
- Django admin support
- Responsive Bootstrap 5 interface
- Custom advanced Midnight Blue and Cyan theme

## Technology

- Python
- Django
- SQLite
- HTML5
- CSS
- Bootstrap 5
- Chart.js

## Project Structure

```text
Student_Record_Management/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── static/
│   └── css/
│       └── style.css
├── templates/
│   ├── base.html
│   ├── student_list.html
│   ├── add_student.html
│   └── edit_student.html
├── student_management/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── students/
    ├── models.py
    ├── forms.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    └── migrations/
```

## Student Fields

- Roll number
- Student name
- Age
- Gender
- Department
- Email
- Phone
- Marks

The project uses one `Student` model and does not use student ForeignKey relationships.

## Local Setup

1. Clone the repository:

   ```powershell
   git clone https://github.com/shivakumar-25p/student-record-management.git
   cd student-record-management
   ```

2. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

4. Apply migrations:

   ```powershell
   python manage.py migrate
   ```

5. Create a Django admin account:

   ```powershell
   python manage.py createsuperuser
   ```

6. Start the server:

   ```powershell
   python manage.py runserver
   ```

7. Open:

   - Application: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

## Routes

| Page | URL |
|---|---|
| Student dashboard/list | `/` |
| Add student | `/add/` |
| Edit student | `/edit/<student_id>/` |
| Delete student | POST `/delete/<student_id>/` |
| CSV export | `/export/` |
| Django admin | `/admin/` |

## Database

The project uses SQLite through `db.sqlite3`. The database is retained in this repository, so downloaded or cloned data can be available immediately. For a clean database, delete `db.sqlite3` locally and run `python manage.py migrate`.

## Screenshots

Add application screenshots here after running the project.

```text
screenshots/dashboard.png
screenshots/add-student.png
screenshots/admin.png
```
