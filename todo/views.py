from rest_framework import generics
from .models import ToDoModel
from .serializers import ToDoSerializer


class ToDoListCreateView(generics.ListCreateAPIView):
    queryset = ToDoModel.objects.all()
    serializer_class = ToDoSerializer


class ToDoRetrieveUpdateDeatroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ToDoModel.objects.all()
    serializer_class = ToDoSerializer