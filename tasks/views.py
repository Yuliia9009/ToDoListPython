from django.shortcuts import render, redirect
from django.http import Http404
from .forms import TaskForm
from .utils import all_tasks, get_task, save_task, delete_task, replace_tasks

def task_list(request):
    tasks = sorted(all_tasks(), key=lambda t: (t.get("is_done", False), t.get("due_date") or ""))
    return render(request, "tasks/list.html", {"tasks": tasks})

def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            data = {
                "id": None,
                "title": form.cleaned_data["title"].strip(),
                "due_date": form.cleaned_data["due_date"].isoformat() if form.cleaned_data["due_date"] else None,
                "is_done": form.cleaned_data["is_done"],
            }
            save_task(data)
            return redirect("tasks:list")
    else:
        form = TaskForm()
    return render(request, "tasks/form.html", {"form": form, "mode": "create"})

def task_update(request, pk: int):
    task = get_task(pk)
    if not task:
        raise Http404("Task not found")
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task["title"] = form.cleaned_data["title"].strip()
            task["due_date"] = form.cleaned_data["due_date"].isoformat() if form.cleaned_data["due_date"] else None
            task["is_done"] = form.cleaned_data["is_done"]
            save_task(task)
            return redirect("tasks:list")
    else:
        form = TaskForm(initial=task)
    return render(request, "tasks/form.html", {"form": form, "mode": "update", "pk": pk})

def task_toggle(request, pk: int):
    task = get_task(pk)
    if not task:
        raise Http404("Task not found")
    task["is_done"] = not task.get("is_done", False)
    save_task(task)
    return redirect("tasks:list")

def task_delete(request, pk: int):
    delete_task(pk)
    return redirect("tasks:list")

def task_clear_completed(request):
    tasks = [t for t in all_tasks() if not t.get("is_done", False)]
    replace_tasks(tasks)
    return redirect("tasks:list")
