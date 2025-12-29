from django.urls import path
from .views import TaskAPI, AddDependency

urlpatterns = [
    path('tasks/', TaskAPI.as_view()),
    path('tasks/<int:id>/dependencies/', AddDependency.as_view()),
]
