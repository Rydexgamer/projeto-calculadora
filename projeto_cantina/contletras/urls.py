from django.urls import path
from . import views

urlpatterns = [
    path("letras", views.home, name="home"),
]