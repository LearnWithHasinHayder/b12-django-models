from django.contrib import admin
from .models import Contact, TodoList, Group

# Register your models here.
# admin.site.register(Contact)
admin.site.register(TodoList)
admin.site.register(Group)

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "group", "message", "created_at")
    search_fields = ("name", "email")
    ordering = ("-created_at",)
    
# @admin.register(TodoList)
# class TodoListAdmin(admin.ModelAdmin):
#     list_display = ("task", "priority", "status", "created_at")
#     list_filter = ("priority", "status")
#     search_fields = ("task",)
#     ordering = ("-created_at",)