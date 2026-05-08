from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    ROLES = (
        ('admin', 'Administrador'),
        ('conserje', 'Conserje'),
        ('residente', 'Residente'),
    )
    rol = models.CharField(max_length=20, choices=ROLES, default='residente')
    telefono = models.CharField(max_length=15, blank=True, null=True)
    torre = models.CharField(max_length=10, blank=True, null=True)
    numero_depto = models.IntegerField(blank=True, null=True)
    
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='usuarios_usuario_set',
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='usuarios_usuario_set',
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions',
    )
    
    def __str__(self):
        return f"{self.username} - {self.get_rol_display()}"