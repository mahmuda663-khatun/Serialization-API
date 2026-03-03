
from django.contrib import admin
from django.urls import path
from myapp.views import*

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',Studentlist),
    path('Student_Details/<int:id>/',Student_Details),
    path('Courselist/',Courselist),
    path('Course_Details/<int:id>/',Course_Details),
    path('Instructorlist/',Instructorlist),
    path('Instructor_Details/<int:id>/',Instructor_Details),
    path('Enrollmentlist/',Enrollmentlist),
    path('Enrollment_Details/<int:id>/',Enrollment_Details),
    path('Assignmentlist/',Assignmentlist),
    path('Assignment_Details/<int:id>/',Assignment_Details),
]
