from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Task

# Home page (redirects to login if not authenticated)
@login_required
def index(request):
    tasks = Task.objects.filter(user=request.user)

    if request.method == "POST":
        task_title = request.POST.get("task")
        if task_title:
            Task.objects.create(user=request.user, title=task_title)
        return redirect("index")

    return render(request, "todo/index.html", {"tasks": tasks})


@login_required
def delete_task(request, task_id):
    task = Task.objects.get(id=task_id, user=request.user)
    task.delete()
    return redirect("index")


@login_required
def toggle_task(request, task_id):
    task = Task.objects.get(id=task_id, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect("index")


# -------- AUTH VIEWS --------
def register_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        if not User.objects.filter(username=username).exists():
            user = User.objects.create_user(username=username, password=password)
            login(request, user)
            return redirect("index")
        else:
            return render(request, "todo/register.html", {"error": "Username already exists"})
    return render(request, "todo/register.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("index")
        else:
            return render(request, "todo/login.html", {"error": "Invalid credentials"})
    return render(request, "todo/login.html")


def logout_view(request):
    logout(request)
    return redirect("login")
