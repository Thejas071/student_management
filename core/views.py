from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count
from django.contrib.auth.views import PasswordResetView, PasswordResetConfirmView
from django.urls import reverse_lazy
from .models import Student, Course
from .forms import (
    StudentForm, CourseForm, UserRegistrationForm, 
    UserLoginForm, CustomPasswordResetForm
)


# ============================================
# PUBLIC VIEWS
# ============================================

def landing_page(request):
    """Landing page with stats and features"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    
    context = {
        'total_students': total_students,
        'total_courses': total_courses,
    }
    return render(request, 'landing.html', context)


def register_view(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to SMS.')
            return redirect('dashboard')
        else:
            messages.error(request, 'Registration failed. Please correct the errors.')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'auth/register.html', {'form': form})


def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = UserLoginForm()
    
    return render(request, 'auth/login.html', {'form': form})


@login_required
def logout_view(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('landing')


class CustomPasswordResetView(PasswordResetView):
    """Custom password reset view"""
    form_class = CustomPasswordResetForm
    template_name = 'auth/password_reset.html'
    email_template_name = 'auth/password_reset_email.html'
    success_url = reverse_lazy('password_reset_done')
    
    def form_valid(self, form):
        messages.success(self.request, 'Password reset email has been sent!')
        return super().form_valid(form)


# ============================================
# DASHBOARD
# ============================================

@login_required
def dashboard_view(request):
    """Dashboard with statistics"""
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    
    # Recent students
    recent_students = Student.objects.select_related('course').order_by('-created_at')[:5]
    
    # Course distribution
    course_stats = Course.objects.annotate(
        student_count=Count('students')
    ).order_by('-student_count')[:5]
    
    context = {
        'total_students': total_students,
        'total_courses': total_courses,
        'recent_students': recent_students,
        'course_stats': course_stats,
    }
    return render(request, 'dashboard.html', context)


# ============================================
# STUDENT CRUD VIEWS
# ============================================

@login_required
def students_list_view(request):
    """List all students"""
    students = Student.objects.select_related('course').order_by('-created_at')
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        students = students.filter(
            name__icontains=search_query
        ) | students.filter(
            email__icontains=search_query
        )
    
    context = {
        'students': students,
        'search_query': search_query,
    }
    return render(request, 'students_list.html', context)


@login_required
def add_student_view(request):
    """Add new student"""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f'Student "{student.name}" added successfully!')
            return redirect('students_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentForm()
    
    return render(request, 'add_student.html', {'form': form})


@login_required
def edit_student_view(request, pk):
    """Edit existing student"""
    student = get_object_or_404(Student, pk=pk)
    
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, f'Student "{student.name}" updated successfully!')
            return redirect('students_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentForm(instance=student)
    
    context = {
        'form': form,
        'student': student,
    }
    return render(request, 'edit_student.html', context)


@login_required
def delete_student_view(request, pk):
    """Delete student"""
    student = get_object_or_404(Student, pk=pk)
    
    if request.method == 'POST':
        student_name = student.name
        student.delete()
        messages.success(request, f'Student "{student_name}" deleted successfully!')
        return redirect('students_list')
    
    return render(request, 'delete_student_confirm.html', {'student': student})


# ============================================
# COURSE CRUD VIEWS
# ============================================

@login_required
def courses_list_view(request):
    """List all courses"""
    courses = Course.objects.annotate(
        student_count=Count('students')
    ).order_by('name')
    
    context = {
        'courses': courses,
    }
    return render(request, 'courses.html', context)


@login_required
def add_course_view(request):
    """Add new course (AJAX compatible)"""
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save()
            messages.success(request, f'Course "{course.name}" added successfully!')
            return redirect('courses_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CourseForm()
    
    return render(request, 'add_course.html', {'form': form})


@login_required
def edit_course_view(request, pk):
    """Edit existing course"""
    course = get_object_or_404(Course, pk=pk)
    
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, f'Course "{course.name}" updated successfully!')
            return redirect('courses_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CourseForm(instance=course)
    
    context = {
        'form': form,
        'course': course,
    }
    return render(request, 'edit_course.html', context)


@login_required
def delete_course_view(request, pk):
    """Delete course"""
    course = get_object_or_404(Course, pk=pk)
    
    if request.method == 'POST':
        course_name = course.name
        course.delete()
        messages.success(request, f'Course "{course_name}" deleted successfully!')
        return redirect('courses_list')
    
    return render(request, 'delete_course_confirm.html', {'course': course})
