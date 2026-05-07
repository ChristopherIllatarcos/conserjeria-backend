from django.db import models

# Create your models here.

#============================================
#---------- MODELO RESIDENTE ----------------
#============================================
class Residente(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    rut = models.CharField(max_length=12, unique=True)
    telefono = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    torre = models.CharField(max_length=10)
    numero_depto = models.IntegerField()
    activo = models.BooleanField(default=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.nombre} {self.apellido} - Depto {self.numero_depto}"
