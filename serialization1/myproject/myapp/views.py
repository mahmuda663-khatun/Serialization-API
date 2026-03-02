from django.shortcuts import render
from myapp.models import*
from myapp.serializers import*
from django.http import JsonResponse
# Create your views here.

def studentlist(r):
    if r.method == 'GET':
        student = studentModel.objects.all()

        serializer = studentSerializer (student, many = True)

        return JsonResponse (serializers.data,safe=False)