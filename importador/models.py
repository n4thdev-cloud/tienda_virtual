# importador/models.py
from django.db import models

class Atomo(models.Model):
    nombre = models.CharField(max_length=100)
    numero_atomico = models.IntegerField()
    electronegatividad = models.FloatField()
    familia = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre