from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    pass

class Medico(models.Model):
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100, default="Gastroenterólogo")
    imagen_url = models.CharField(max_length=500, default="https://cdn-icons-png.flaticon.com/512/3774/3774299.png")

    def __str__(self):
        return self.nombre

class Cita(models.Model):
    paciente_nombre = models.CharField(max_length=150)
    paciente_email = models.EmailField()
    motivo = models.TextField()
    fecha = models.CharField(max_length=20, default="2026-04-10") 
    hora = models.CharField(max_length=20, default="08:00")
    medico = models.ForeignKey(Medico, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.paciente_nombre} - {self.medico.nombre}"