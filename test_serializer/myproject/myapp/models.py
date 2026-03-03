from django.db import models

# Create your models here.
class StudentAPIModel(models.Model):
    first_name = models.CharField(max_length=100,null=True)
    last_name = models.CharField(max_length=100,null=True)
    email = models.EmailField(null=True)
    enrollment_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.first_name
    
class CourseAPIModel(models.Model):
    name = models.CharField(max_length=100,null=True)
    description = models.TextField(null=True)
    credits = models.IntegerField(null=True)

    def __str__(self):
        return self.name

class InstructorAPIMOdel(models.Model):
    first_name = models.CharField(max_length=100,null=True)
    last_name = models.CharField(max_length=100,null=True)
    email = models.EmailField(null=True)
    courses = models.ManyToManyField(CourseAPIModel,blank=True)

    def __str__(self):
        return self.first_name
    
class EnrollmentAPIModel(models.Model):
    student = models.ForeignKey(StudentAPIModel,on_delete=models.CASCADE,related_name='student',null=True)
    course = models.ForeignKey(CourseAPIModel,on_delete=models.CASCADE,related_name='course',null=True)
    enrollment_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.student.first_name
    
class AssignmentAPIModel(models.Model):
    course = models.ForeignKey(CourseAPIModel,on_delete=models.CASCADE,related_name='course_A',null=True)
    titel = models.CharField(max_length=100,null=True)
    description = models.TextField(null=True)
    due_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.titel