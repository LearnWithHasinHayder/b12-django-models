from django.db import models

# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message= models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    group = models.ForeignKey("Group",on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return self.name
    
class TodoList(models.Model):
    task = models.CharField(255)
    priority = models.IntegerField(default=3)
    status = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.task
    
class Group(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name