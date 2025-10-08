from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

# Home page: shows all tasks
def home(request):
    if request.method == 'POST':
        new_task = request.POST.get('taskname')
        if new_task:
            Task.objects.create(title=new_task)
        return redirect('home')
    
    tasks = Task.objects.all()
    return render(request, 'home.html', {'tasks': tasks})

# Delete a task
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('home')

# Toggle complete/incomplete
def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('home')
