from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm
from django.contrib.auth.decorators import login_required
from .forms import SignupForm
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.urls import reverse
from django.core.paginator import Paginator
from django.db.models import Q
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import TaskSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
from rest_framework.viewsets import ModelViewSet


@login_required
def task_list(request):
   status = request.GET.get('status')

   query =  request.GET.get('q','').strip()

   all_tasks = Task.objects.filter(user=request.user)
   
   total = all_tasks.count()
   pending = all_tasks.filter(completed=False).count()
   completed = all_tasks.filter(completed=True).count()

   filtered_tasks = all_tasks   
   
   if status == 'pending':
      filtered_tasks = filtered_tasks.filter(completed=False)
   elif status == 'completed':
       filtered_tasks = filtered_tasks.filter(completed=True)

   if query:
       words = query.split()

       for word in words:
           filtered_tasks = filtered_tasks.filter(
               Q(title__icontains=word) | Q(description__icontains=word)
           )

   tasks = filtered_tasks

   paginator = Paginator(tasks, 5)
   page_number = request.GET.get('page')
   page_obj = paginator.get_page(page_number)
   query_params = request.GET.copy()
   query_params.pop('page',None)
   form = TaskForm()
      
   return render(request, 'tasks/task_list.html', {
         'tasks': page_obj,
         'page_obj': page_obj,
         'form': form,
         'status': status,
         'total': total,
         'pending' : pending,
         'completed': completed,
         'q': query,
         'query_params': query_params.urlencode(),
   })



@login_required
@require_POST
def create_task(request):
    form = TaskForm(request.POST)

    if form.is_valid():
        task = form.save(commit=False)
        task.user = request.user
        task.save()

        messages.success(request, "Task added successfully")

    return redirect('task_list')



@login_required
@require_POST
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.delete()
    messages.success(request,"Task deleted")
   
    query_string = request.POST.get('query_string')
    
    if query_string:
        return redirect(f"{reverse('task_list')}?{query_string}")
    else:
        return redirect('task_list')



@login_required
@require_POST
def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = not task.completed
    task.save()
    messages.success(request, "Task status updated")
   
    query_string = request.POST.get('query_string')

    if query_string:
        return redirect(f"{reverse('task_list')}?{query_string}")
    else:
        return redirect('task_list')

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            print(form.errors)
    else:
        form = SignupForm()

    return render(request, 'signup.html', {'form': form})



@login_required
def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)

    form = TaskForm(request.POST or None, instance=task)

    if form.is_valid():
        form.save()
        return redirect("task_list")
    
    return render(request, "tasks/edit_task.html", {"form": form})
    
    
    
class TaskViewSet(ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        


