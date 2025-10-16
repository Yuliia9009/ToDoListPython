from django.urls import path
from . import views

app_name = "tasks"

urlpatterns = [
    path("", views.task_list, name="list"),
    path("add/", views.task_create, name="create"),
    path("edit/<int:pk>/", views.task_update, name="update"),
    path("toggle/<int:pk>/", views.task_toggle, name="toggle"),
    path("delete/<int:pk>/", views.task_delete, name="delete"),
    path("clear/", views.task_clear_completed, name="clear_completed"),
]
