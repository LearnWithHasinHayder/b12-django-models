from django.urls import path
from . import views
app_name = 'contact'

urlpatterns = [
    path('contacts/', views.index, name="contact_list"),
    path('practice/', views.practice, name="practice")
]
