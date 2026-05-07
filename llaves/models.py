from django.db import models
from residentes.models import Residente

class Llave(models.Model):
    TIPOS_LLAVE = [
        ('departamento', 'Llave de Departamento'),
        ('bodega', 'Llave de Bodega'),
        ('salon', 'Llave de Salón Comunal'),
        ('piscina', 'Llave de Piscina'),
        ('gimnasio', 'Llave de Gimnasio'),
        ('otro', 'Otro'),
    ]
    
    residente = models.ForeignKey(Residente, on_delete=models.CASCADE)
    tipo_llave = models.CharField(max_length=20, choices=TIPOS_LLAVE)
    identificador = models.CharField(max_length=50, help_text="Número o identificación de la llave")
    fecha_prestamo = models.DateTimeField(auto_now_add=True)
    fecha_devolucion = models.DateTimeField(null=True, blank=True)
    motivo = models.CharField(max_length=200)
    observaciones = models.TextField(blank=True)
    devuelta = models.BooleanField(default=False)
    fecha_limite = models.DateTimeField(null=True, blank=True, help_text="Fecha límite para devolución")
    
    def __str__(self):
        estado = "Devuelta" if self.devuelta else "Prestada"
        return f"{self.get_tipo_llave_display()} - {self.residente} - {estado}"
    
    @property
    def esta_atrasada(self):
        from django.utils import timezone
        if not self.devuelta and self.fecha_limite:
            return timezone.now() > self.fecha_limite
        return False