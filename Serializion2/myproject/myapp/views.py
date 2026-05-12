from django.shortcuts import render
from myapp.models import*
from myapp.Serializations import*
from django.http import JsonResponse,HttpResponse
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
# Create your views here.

@csrf_exempt
def studentlist(r):
    if r.method == 'GET':
        student = StudentModel.objects.all()

        serilizer = StudentSerializer (student,many=True)
        return JsonResponse(serilizer.data,safe=False)
    
    elif r.method == 'POST':
        data = JSONParser().parse(r)
        serilizer = StudentSerializer(data=data)
        if serilizer.is_valid():
            serilizer.save()
            return JsonResponse(serilizer.data,status=201)
        return JsonResponse(serilizer.errors,status=400)

@csrf_exempt    
def student_details(r,id):
    student = StudentModel.objects.get(id=id)

    if r.method == 'GET':
        serilizer = StudentSerializer (student)
        return JsonResponse(serilizer.data)
    
    elif r.method == 'PUT':
        data = JSONParser().parse(r)
        serilizer = StudentSerializer(student,data=data)
        if serilizer.is_valid():
            serilizer.save()
            return JsonResponse(serilizer.data)
        return JsonResponse(serilizer.errors,status=400)
    
    if r.method == 'DELETE':
        student.delete()
        return HttpResponse(status=204)

@csrf_exempt    
def Teacherlist(r):
    if r.method == "GET":
        teacher = TeacherModel.objects.all()
        serializer = TeacherSerializer (teacher,many=True)
        return JsonResponse(serializer.data,safe=False)
    
    elif r.method=="POST":
        data = JsonResponse().parse(r)
        serializer = TeacherSerializer (data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
        return JsonResponse(serializer.errors,status=400)

@csrf_exempt
def Teacher_details(r,id):
    teacher = TeacherModel.objects.get(id=id)

    if r.method == "GET":
        teacher = TeacherModel.objects.all()
        serializer = TeacherSerializer (teacher)
        return JsonResponse(serializer.data)
    
    elif r.method=="POST":
        data = JsonResponse().parse(r)
        serializer = TeacherSerializer (teacher,data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data)
        return JsonResponse(serializer.errors,status=400)
    
    elif r.method=="DELETE":
        teacher.delete()
        return HttpResponse(status=204)