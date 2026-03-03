from django.contrib import admin
from myapp.models import*
# Register your models here.

admin.site.register(StudentAPIModel)
admin.site.register(CourseAPIModel)
admin.site.register(InstructorAPIMOdel)
admin.site.register(EnrollmentAPIModel)
admin.site.register(AssignmentAPIModel)