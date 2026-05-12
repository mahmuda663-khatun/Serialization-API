
from django.contrib import admin
from django.urls import path
from myapp.views import*

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',studentlist),
    path('student_details/<int:id>/',student_details),
    path('Teacherlist',Teacherlist),
    path('Teacher_details/<int:id>/',Teacher_details),
]
