from django.db import models
from django.contrib.auth.models import AbstractUser

class UserModel(AbstractUser):
    student_name=models.CharField(max_length=100, null=True)
    student_id = models.CharField(max_length=100, null=True)
    
    def __str__(self):
        return self.username

class ProjectModel(models.Model):
    STATUS_CHOICE = [
        ("NotStarted", "NotStarted"),
        ("InProgress", "InProgress"),
        ("Completed", "Completed"),
    ]
    project_name=models.CharField(max_length=200, null=True)
    project_description=models.TextField(null=True)
    project_status=models.CharField(choices=STATUS_CHOICE, max_length=20, null=True)
    deadline=models.DateField(null=True)
    created_by=models.ForeignKey(UserModel, on_delete=models.CASCADE, null=True, related_name='userinfo')

    def __str__(self):
        return self.project_name