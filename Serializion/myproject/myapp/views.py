from django.shortcuts import render
from myapp.models import*
from myapp.serialization import *
from django.http import JsonResponse,HttpResponse
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
@csrf_exempt
def studentlist(r):
    if r.method == 'GET':
        student = StudentModel.objects.all()

        serializer = StudentSerializer(student,many=True)

        return JsonResponse (serializer.data,safe=False)
    
    elif r.method == "POST":
        data = JSONParser().parse(r)
        serializer = StudentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data, status=201)
        return JsonResponse(serializer.errors, status=400)
    
def StudentDetails(r,id):
    student = StudentModel.objects.get(id=id)

    if r.method == 'GET':
        
        serializer = StudentSerializer(student)
        return JsonResponse(serializer.data)
    
    elif r.method == "PUT":
        data = JSONParser().parse(r)
        serializer = StudentSerializer(student,data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data)
        return JsonResponse(serializer.errors,status=400)
    
    elif r.method == "DELETE":
        student.delete()
        return HttpResponse(status=204)