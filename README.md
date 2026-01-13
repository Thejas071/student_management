# Student Management System (SMS)

A modern, full-featured Student Management System built with Django and premium UI/UX design.

## Features

- **User Authentication**: Login, Registration, Password Reset
- **Student Management**: Complete CRUD operations for students
- **Course Management**: Create, edit, delete courses
- **Dashboard**: Real-time statistics and insights
- **Premium UI**: Modern, clean design with blue & gray color palette
- **Responsive Design**: Mobile-friendly interface
- **Search Functionality**: Quick student search
- **Database**: SQLite (default) or MySQL support

## Technology Stack

- **Backend**: Django 4.2+ (Python)
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Database**: SQLite / MySQL
- **Fonts**: Google Fonts (Poppins)
- **Icons**: Bootstrap Icons

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Install Dependencies

```bash
pip install django
```

For MySQL support (optional):
```bash
pip install mysqlclient
```

### Step 2: Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### Step 4: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## Project Structure

```
student_management/
│
├── sms_project/
│   ├── __init__.py
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
│
├── core/
│   ├── models.py            # Student & Course models
│   ├── views.py             # All view functions
│   ├── urls.py              # App URLs
│   ├── forms.py             # Form definitions
│   ├── admin.py             # Admin configuration
│   └── apps.py
│
├── templates/
│   ├── base.html            # Base template
│   ├── landing.html         # Landing page
│   ├── dashboard.html       # Dashboard
│   ├── students_list.html   # Student list
│   ├── add_student.html     # Add student form
│   ├── edit_student.html    # Edit student form
│   ├── courses.html         # Course management
│   ├── add_course.html      # Add course
│   ├── edit_course.html     # Edit course
│   └── auth/
│       ├── login.html
│       ├── register.html
│       ├── password_reset.html
│       └── ...
│
├── static/
│   └── css/
│       └── style.css        # Premium custom CSS
│
├── manage.py
└── README.md
```

## Configuration

### Database Configuration (MySQL)

To use MySQL instead of SQLite, edit `sms_project/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'sms_database',
        'USER': 'root',
        'PASSWORD': 'yourpassword',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

Then run:
```bash
python manage.py migrate
```

## Usage

### 1. Access the Landing Page
Navigate to `http://127.0.0.1:8000/`

### 2. Register/Login
- Click "Sign Up" to create an account
- Or "Login" if you already have an account

### 3. Dashboard
After login, you'll see:
- Total students and courses
- Recent enrollments
- Top courses statistics

### 4. Student Management
- **Add Student**: Click "Add New Student" button
- **View Students**: Navigate to "Students" in sidebar
- **Edit Student**: Click edit icon in student list
- **Delete Student**: Click delete icon (confirmation required)
- **Search**: Use search bar to find students by name/email

### 5. Course Management
- **Add Course**: Click "Add New Course"
- **View Courses**: Navigate to "Courses" in sidebar
- **Edit Course**: Click edit button on course card
- **Delete Course**: Click delete button (warning: removes enrolled students)

### 6. Admin Panel
Access Django admin at: `http://127.0.0.1:8000/admin/`

## Features Highlight

### Authentication System
- Secure user registration
- Login with username/password
- Password reset via email
- Protected routes (login required)

### CRUD Operations
- **Create**: Add new students and courses
- **Read**: View all records with search/filter
- **Update**: Edit existing records
- **Delete**: Remove records with confirmation

### Premium UI/UX
- Clean white background
- Blue (#2563EB) and gray (#64748B) color scheme
- Smooth hover animations
- Responsive design
- Bootstrap 5 components
- Custom CSS styling
- Glass morphism effects
- Gradient backgrounds

### Dashboard Features
- Real-time statistics
- Recent student enrollments
- Course distribution charts
- Quick navigation

## Database Models

### Student Model
```python
- name: CharField (max 100)
- email: EmailField (unique)
- age: IntegerField
- course: ForeignKey to Course
- address: TextField (optional)
- phone: CharField (optional)
- enrollment_date: DateField (auto)
```

### Course Model
```python
- name: CharField (max 100, unique)
- description: TextField (optional)
- created_at: DateTimeField (auto)
```

## Security Features

- CSRF protection
- Password validation
- SQL injection protection (Django ORM)
- XSS protection
- Secure session management

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8080
```

### Static Files Not Loading
```bash
python manage.py collectstatic
```

### Database Errors
```bash
python manage.py migrate --run-syncdb
```

## Development

### Adding New Features
1. Create models in `core/models.py`
2. Create forms in `core/forms.py`
3. Add views in `core/views.py`
4. Define URLs in `core/urls.py`
5. Create templates in `templates/`

### Running Tests
```bash
python manage.py test
```

## License

This project is open-source and available for educational purposes.

## Credits

- Bootstrap 5: https://getbootstrap.com/
- Bootstrap Icons: https://icons.getbootstrap.com/
- Google Fonts (Poppins): https://fonts.google.com/

## Support

For issues or questions, please create an issue in the repository.

---

**Built with ❤️ using Django and Bootstrap 5**
