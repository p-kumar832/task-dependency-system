from django.db import models

class Task(models.Model):
    STATUS = [
        ('pending', 'pending'),
        ('in_progress', 'in_progress'),
        ('completed', 'completed'),
        ('blocked', 'blocked'),
    ]
    title = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS, default='pending')

class TaskDependency(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='deps')
    depends_on = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='used_by')
