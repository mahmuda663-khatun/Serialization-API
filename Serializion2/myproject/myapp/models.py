from django.db import models

# Create your models here.
class StudentModel(models.Model):
    name = models.CharField(max_length=100,null=True)
    roll = models.IntegerField(null=True)
    address = models.CharField(max_length=100,null=True)

    def __str__(self):
        return self.name
    
class TeacherModel(models.Model):
    name = models.CharField(max_length=100,null=True)
    age = models.IntegerField(null=True)
    address = models.CharField(max_length=100,null=True)

    def __str__(self):
        return self.name
    
class DepartmentModel(models.Model):
    dep_name = models.CharField(max_length=100,null=True)
    dep_student = models.IntegerField(null=True)

    def __str__(self):
        return self.dep_name
    
class DoctorModel(models.Model):
    name = models.CharField(max_length=100,null=True)
    specialist = models.CharField(max_length=100,null=True)

    def __str__(self):
        return self.name
    
class PatiantModel(models.Model):
    name = models.CharField(max_length=100,null=True)
    age = models.IntegerField(null=True)
    address = models.CharField(max_length=100,null=True)

    def __str__(self):
        return self.name