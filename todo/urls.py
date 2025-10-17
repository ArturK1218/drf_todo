from django.urls import path
from .views import ToDoListCreateView, ToDoRetrieveUpdateDeatroyView

urlpatterns = [
    path('todos/', ToDoListCreateView.as_view(), name='todo-list'),
    path('todos/<int:pk>', ToDoRetrieveUpdateDeatroyView.as_view(), name='todo-detail'),
]
