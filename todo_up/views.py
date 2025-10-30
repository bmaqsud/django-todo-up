from django.shortcuts import render
from django.http.request import HttpRequest
from django.http.response import HttpResponse

tasks = []

def about_view(request):
    return HttpResponse("Bu About sahifasi")

def home_view(request: HttpRequest) -> HttpResponse:
    return render(request=request, template_name='index.html')

def tasks_list_view(request: HttpRequest) -> HttpResponse:  
    context = {'tasks': tasks}
    print(context)
    return render(request, 'tasks.html', context)

def add_task_view(request: HttpRequest) -> HttpResponse:
    if request.method == 'GET':
        return render(request, 'add_task.html')
    elif request.method == 'POST':
        task = request.POST.get('title')
        print(request.POST)
        print(task)
        if task:
            tasks.append({'task': task, 'completed': False})
        return render(request, 'add_task.html', {'message': 'Vazifa qo‘shildi!'})

def complete_task_view(request: HttpRequest, task_id: int) -> HttpResponse:
    for task in tasks:
        if id(task) == task_id:
            task['completed'] = True
            break
    return tasks_list_view(request)

def delete_task_view(request: HttpRequest, task_id: int) -> HttpResponse:
    global tasks
    tasks = [task for task in tasks if id(task) != task_id]
    return tasks_list_view(request)
