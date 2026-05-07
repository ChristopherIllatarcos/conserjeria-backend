from django.db import models
from residentes.models import Residente

# Create your models here.

#============================================
#---------- MODELO PAQUETE -------------------
#============================================
class Paquete(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('entregado', 'Entregado'),
        ('retenido', 'Retenido'),
    ]
    
    destinatario = models.ForeignKey(Residente, on_delete=models.CASCADE)
    remitente = models.CharField(max_length=100)
    fecha_recibido = models.DateTimeField(auto_now_add=True)
    fecha_entregado = models.DateTimeField(null=True, blank=True)
    codigo_seguimiento = models.CharField(max_length=50, blank=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    notas = models.TextField(blank=True)
    
    def __str__(self):
        return f"Paquete de {self.remitente} para {self.destinatario}"