# importador/urls.py
from django.urls import path
from .views import importar_archivo, lista_atomos

urlpatterns = [
    path('importar/', importar_archivo, name='importar'),
    path('atomos/', lista_atomos, name='lista_atomos'),
]