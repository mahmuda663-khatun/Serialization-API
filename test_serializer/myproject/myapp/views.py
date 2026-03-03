from django.shortcuts import render
from myapp.models import*
from myapp.Serializations import*
from django.http import JsonResponse,HttpResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser 
# Create your views here.

@csrf_exempt
def Studentlist(r):
    if r.method == 'GET':
        student = StudentAPIModel.objects.all()
        serializer = StudentSerializer(student,many=True)
        return JsonResponse(serializer.data,safe=False)
    
    elif r.method=='POST':
        data = JSONParser().parse(r)
        serializer = StudentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
        return JsonResponse(serializer.errors,status=400)

@csrf_exempt   
def Student_Details(r,id):
    student_data = StudentAPIModel.objects.get(id=id)

    if r.method == 'GET':
        student = StudentAPIModel.objects.all()
        serializer = StudentSerializer(student)
        return JsonResponse(serializer.data)
    
    elif r.method=='PUT':
        data = JSONParser().parse(r)
        serializer = StudentSerializer(student_data,data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
        return JsonResponse(serializer.errors,status=400)
    
    elif r.method=='DELETE':
        student_data.delete()
        return HttpResponse(status=204)
    
# start CourserAPIModel #
@csrf_exempt      
def Courselist(r):
    if r.method == 'GET':
        course = CourseAPIModel.objects.all()
        serializer = CourseSerializer(course,many=True)
        return JsonResponse(serializer.data,safe=False)
    
    elif r.method=='POST':
        data = JSONParser().parse(r)
        serializer = CourseSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
        return JsonResponse(serializer.errors,status=400)

@csrf_exempt   
def Course_Details(r,id):
    course_data = CourseAPIModel.objects.get(id=id)

    if r.method == 'GET':
        course = CourseAPIModel.objects.all()
        serializer = CourseSerializer(course)
        return JsonResponse(serializer.data)
    
    elif r.method=='PUT':
        data = JSONParser().parse(r)
        serializer = CourseSerializer(course_data,data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
        return JsonResponse(serializer.errors,status=400)
    
    elif r.method=='DELETE':
        course_data.delete()
        return HttpResponse(status=204)

# start InstructorAPIMOdel #

@csrf_exempt      
def Instructorlist(r):
    if r.method == 'GET':
        instructor = InstructorAPIMOdel.objects.all()
        serializer = InstructorSerializer(instructor,many=True)
        return JsonResponse(serializer.data,safe=False)
    
    elif r.method=='POST':
        data = JSONParser().parse(r)
        serializer = InstructorSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
        return JsonResponse(serializer.errors,status=400)

@csrf_exempt   
def Instructor_Details(r,id):
    Instructor_data = InstructorAPIMOdel.objects.get(id=id)

    if r.method == 'GET':
        course = InstructorAPIMOdel.objects.all()
        serializer = InstructorSerializer(course)
        return JsonResponse(serializer.data)
    
    elif r.method=='PUT':
        data = JSONParser().parse(r)
        serializer = InstructorSerializer(Instructor_data,data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
        return JsonResponse(serializer.errors,status=400)
    
    elif r.method=='DELETE':
        Instructor_data.delete()
        return HttpResponse(status=204)

# start EnrollmentAPIModel #  
@csrf_exempt      
def Enrollmentlist(r):
    if r.method == 'GET':
        Enrollment = InstructorAPIMOdel.objects.all()
        serializer = InstructorSerializer(Enrollment,many=True)
        return JsonResponse(serializer.data,safe=False)
    
    elif r.method=='POST':
        data = JSONParser().parse(r)
        serializer = InstructorSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
        return JsonResponse(serializer.errors,status=400)

@csrf_exempt   
def Enrollment_Details(r,id):
    Enrollment_data = EnrollmentAPIModel.objects.get(id=id)

    if r.method == 'GET':
        course = EnrollmentAPIModel.objects.all()
        serializer = EnrollmentSerializer(course)
        return JsonResponse(serializer.data)
    
    elif r.method=='PUT':
        data = JSONParser().parse(r)
        serializer = EnrollmentSerializer(Enrollment_data,data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
        return JsonResponse(serializer.errors,status=400)
    
    elif r.method=='DELETE':
        Enrollment_data.delete()
        return HttpResponse(status=204)

# start AssignmentAPIModel #
@csrf_exempt      
def Assignmentlist(r):
    if r.method == 'GET':
        Assignment = AssignmentAPIModel.objects.all()
        serializer = AssignmentSerializer(Assignment,many=True)
        return JsonResponse(serializer.data,safe=False)
    
    elif r.method=='POST':
        data = JSONParser().parse(r)
        serializer = AssignmentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
        return JsonResponse(serializer.errors,status=400)

@csrf_exempt   
def Assignment_Details(r,id):
    Assignment_data = AssignmentAPIModel.objects.get(id=id)

    if r.method == 'GET':
        Assignment = AssignmentAPIModel.objects.all()
        serializer = AssignmentSerializer(Assignment)
        return JsonResponse(serializer.data)
    
    elif r.method=='PUT':
        data = JSONParser().parse(r)
        serializer = AssignmentSerializer(Assignment_data,data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
        return JsonResponse(serializer.errors,status=400)
    
    elif r.method=='DELETE':
        Assignment_data.delete()
        return HttpResponse(status=204)
