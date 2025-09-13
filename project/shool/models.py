from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=20)
    department = models.CharField(max_length=20)
    credits = models.CharField(max_length=20)
    def __str__(self):
        return f"{self.title} {self.department} {self.credits}"
    

class Student(models.Model):
    name = models.CharField(max_length=30)
    student_id = models.IntegerField()
    email = models.EmailField(max_length=30)
    def __str__(self):
        return self.name
    

class Enrollment(models.Model):
    student=models.ForeignKey(Student, on_delete=models.CASCADE)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    enrollment_date = models.DateField()
    grade = models.IntegerField()
    semester = models.IntegerField()