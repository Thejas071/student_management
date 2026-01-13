from django.test import TestCase
from django.contrib.auth.models import User
from .models import Course, Student


class CourseModelTest(TestCase):
    def setUp(self):
        self.course = Course.objects.create(
            name="Computer Science",
            description="CS course"
        )
    
    def test_course_creation(self):
        self.assertEqual(self.course.name, "Computer Science")
        self.assertEqual(str(self.course), "Computer Science")
    
    def test_student_count(self):
        self.assertEqual(self.course.student_count(), 0)


class StudentModelTest(TestCase):
    def setUp(self):
        self.course = Course.objects.create(name="Mathematics")
        self.student = Student.objects.create(
            name="John Doe",
            email="john@example.com",
            age=20,
            course=self.course
        )
    
    def test_student_creation(self):
        self.assertEqual(self.student.name, "John Doe")
        self.assertEqual(self.student.email, "john@example.com")
        self.assertEqual(self.student.age, 20)
        self.assertEqual(self.student.course, self.course)
    
    def test_student_str(self):
        self.assertEqual(str(self.student), "John Doe - john@example.com")
