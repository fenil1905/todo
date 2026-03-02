from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Task
# Create your views here.

def addTask(request):
    task = request.POST['task'] #task is nathing it's a input => name attribute.
    Task.objects.create(task=task)
    return redirect('home')

def mark_as_done(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = True
    task.save()
    return redirect('home')

def mark_as_undone(request, pk):
    task = Task.objects.get(pk=pk)
    task.completed = False
    task.save()
    return redirect('home')

def delete_task(request, pk):
    task = Task.objects.get(pk=pk)
    task.delete()
    return redirect('home')

def edit_task(request, pk):
    task = Task.objects.get(pk=pk)
    task.task = request.POST['task']
    task.save()
    return redirect('home')

