# Student Management System - Quick Start Guide

## 🚀 Quick Start (3 Steps)

### Step 1: Install Django
```bash
pip install django
```

### Step 2: Setup Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Admin User
```bash
python manage.py createsuperuser
```
Enter username, email, and password when prompted.

### Step 4: Run Server
```bash
python manage.py runserver
```

Visit: **http://127.0.0.1:8000/**

---

## 📋 Complete Features

### ✅ Authentication
- [x] User Registration
- [x] User Login
- [x] Password Reset
- [x] Protected Routes
- [x] Logout Functionality

### ✅ Student Management
- [x] Add Student
- [x] View All Students
- [x] Edit Student
- [x] Delete Student
- [x] Search Students
- [x] Student Details

### ✅ Course Management
- [x] Add Course
- [x] View All Courses
- [x] Edit Course
- [x] Delete Course
- [x] Course Statistics

### ✅ Dashboard
- [x] Total Students Count
- [x] Total Courses Count
- [x] Recent Enrollments
- [x] Course Distribution
- [x] Quick Actions

### ✅ UI/UX Features
- [x] Premium Design
- [x] Responsive Layout
- [x] Smooth Animations
- [x] Modern Color Scheme
- [x] Bootstrap 5
- [x] Custom CSS
- [x] Glass Morphism
- [x] Hover Effects

---

## 🎨 Design Specifications

### Color Palette
- **Primary**: #2563EB (Blue)
- **Primary Dark**: #1E40AF
- **Secondary**: #64748B (Gray)
- **Success**: #10B981 (Green)
- **Danger**: #EF4444 (Red)
- **Warning**: #F59E0B (Orange)
- **Background**: #F8FAFC (Light Gray)
- **White**: #FFFFFF

### Typography
- **Font**: Poppins (Google Fonts)
- **Weights**: 300, 400, 500, 600, 700

### Components
- **Border Radius**: 12px
- **Shadows**: Subtle, layered
- **Spacing**: Consistent padding/margins
- **Transitions**: 0.3s ease

---

## 📁 File Structure Overview

```
student_management/
│
├── 📁 sms_project/          # Django project settings
│   ├── __init__.py
│   ├── settings.py          # Database, apps, middleware
│   ├── urls.py              # Root URL config
│   ├── wsgi.py
│   └── asgi.py
│
├── 📁 core/                 # Main application
│   ├── models.py            # Student & Course models
│   ├── views.py             # All view logic
│   ├── urls.py              # App-specific URLs
│   ├── forms.py             # Django forms
│   ├── admin.py             # Admin panel config
│   ├── tests.py             # Unit tests
│   └── apps.py
│
├── 📁 templates/            # HTML templates
│   ├── base.html            # Base layout
│   ├── landing.html         # Home page
│   ├── dashboard.html       # Dashboard
│   ├── students_list.html
│   ├── add_student.html
│   ├── edit_student.html
│   ├── courses.html
│   ├── add_course.html
│   ├── edit_course.html
│   └── 📁 auth/             # Authentication templates
│       ├── login.html
│       ├── register.html
│       ├── password_reset.html
│       ├── password_reset_done.html
│       ├── password_reset_confirm.html
│       ├── password_reset_complete.html
│       └── password_reset_email.html
│
├── 📁 static/               # Static files
│   └── 📁 css/
│       └── style.css        # Premium custom CSS (500+ lines)
│
├── manage.py                # Django management
├── README.md                # Documentation
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore rules
├── setup.bat               # Windows setup script
└── setup.sh                # Unix/Mac setup script
```

---

## 🔐 Default Pages & URLs

| Page | URL | Description |
|------|-----|-------------|
| Landing | `/` | Public homepage |
| Login | `/login/` | User login |
| Register | `/register/` | User signup |
| Password Reset | `/password-reset/` | Reset password |
| Dashboard | `/dashboard/` | Main dashboard (protected) |
| Students List | `/students/` | All students (protected) |
| Add Student | `/students/add/` | Add new student |
| Edit Student | `/students/edit/<id>/` | Edit student |
| Delete Student | `/students/delete/<id>/` | Delete student |
| Courses | `/courses/` | All courses (protected) |
| Add Course | `/courses/add/` | Add new course |
| Edit Course | `/courses/edit/<id>/` | Edit course |
| Delete Course | `/courses/delete/<id>/` | Delete course |
| Admin Panel | `/admin/` | Django admin |

---

## 💻 Using the System

### 1. First Time Setup
```bash
# Install dependencies
pip install django

# Setup database
python manage.py makemigrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Start server
python manage.py runserver
```

### 2. Adding Sample Data

#### Via Admin Panel:
1. Go to `http://127.0.0.1:8000/admin/`
2. Login with superuser credentials
3. Add courses first
4. Then add students

#### Via Web Interface:
1. Register/Login at `http://127.0.0.1:8000/`
2. Navigate to "Add Course"
3. Create some courses
4. Navigate to "Add Student"
5. Add students with course assignment

### 3. Common Operations

#### Search Students
- Go to Students page
- Use search bar at top
- Search by name or email
- Results update automatically

#### Edit Student
- Go to Students list
- Click edit icon (pencil)
- Update information
- Click "Update Student"

#### Delete Student
- Go to Students list
- Click delete icon (trash)
- Confirm in modal
- Student removed

#### Manage Courses
- Navigate to Courses
- View all courses with student count
- Edit or delete as needed
- Warning: Deleting course removes enrolled students

---

## 🛠️ Configuration

### Using MySQL Instead of SQLite

1. Install MySQL driver:
```bash
pip install mysqlclient
```

2. Edit `sms_project/settings.py`:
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

3. Create database:
```sql
CREATE DATABASE sms_database CHARACTER SET utf8mb4;
```

4. Run migrations:
```bash
python manage.py migrate
```

### Email Configuration (Password Reset)

Edit `sms_project/settings.py`:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

---

## 🐛 Troubleshooting

### Problem: Port 8000 already in use
**Solution:**
```bash
python manage.py runserver 8080
```

### Problem: Static files not loading
**Solution:**
```bash
python manage.py collectstatic
```

### Problem: Module not found error
**Solution:**
```bash
pip install django
```

### Problem: Database migration errors
**Solution:**
```bash
python manage.py migrate --run-syncdb
```

### Problem: Permission denied on setup.sh
**Solution:**
```bash
chmod +x setup.sh
./setup.sh
```

---

## 🧪 Testing

Run unit tests:
```bash
python manage.py test
```

Run specific test:
```bash
python manage.py test core.tests.CourseModelTest
```

---

## 📊 Database Schema

### Student Table
| Field | Type | Constraints |
|-------|------|-------------|
| id | Integer | Primary Key, Auto |
| name | CharField(100) | Required |
| email | EmailField | Unique, Required |
| age | Integer | Required |
| course_id | Foreign Key | Required, CASCADE |
| address | TextField | Optional |
| phone | CharField(15) | Optional |
| enrollment_date | DateField | Auto Now Add |
| created_at | DateTime | Auto Now Add |
| updated_at | DateTime | Auto Now |

### Course Table
| Field | Type | Constraints |
|-------|------|-------------|
| id | Integer | Primary Key, Auto |
| name | CharField(100) | Unique, Required |
| description | TextField | Optional |
| created_at | DateTime | Auto Now Add |
| updated_at | DateTime | Auto Now |

---

## 🎯 Best Practices

1. **Always create courses before students**
2. **Use strong passwords for admin**
3. **Backup database regularly**
4. **Test in development before production**
5. **Keep Django updated**
6. **Use environment variables for secrets**
7. **Enable HTTPS in production**

---

## 📱 Mobile Responsive

The system is fully responsive:
- ✅ Desktop (1200px+)
- ✅ Tablet (768px - 1199px)
- ✅ Mobile (< 768px)

---

## 🔒 Security Features

- CSRF Protection
- XSS Prevention
- SQL Injection Protection
- Password Hashing (PBKDF2)
- Session Security
- Login Required Decorators

---

## 📈 Performance

- Optimized database queries
- Static file caching
- Lazy loading
- Minimal HTTP requests

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

---

## 📞 Support

For issues:
1. Check troubleshooting section
2. Review Django documentation
3. Check error logs
4. Create GitHub issue

---

## 📄 License

Open source - Educational use

---

**Built with Django 4.2+ and Bootstrap 5** ❤️
