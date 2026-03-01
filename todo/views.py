from django.shortcuts import render
from django.http import HttpResponse
from .models import Task
# Create your views here.

def addTask(request):
    task = request.POST['task'] #task is nathing it's a input => name attribute.
    Task.objects.create(task=task)
    return redirect('home')