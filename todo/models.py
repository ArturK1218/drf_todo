from django.db import models
from django.contrib.auth.models import User

class ToDoModel(models.Model):
    title = models.CharField(max_length=150)
    description = models.CharField(max_length=255, blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='todos')

    def __str__(self):
        return self.title