from django.urls import path
from . import views

urlpatterns = [
    path('paquetes/', views.lista_paquetes, name='lista_paquetes'),
    path('paquetes/<int:id>/', views.detalle_paquete, name='detalle_paquete'),
    path('paquetes/pendientes/', views.paquetes_pendientes, name='paquetes_pendientes'),
    path('paquetes/<int:id>/entregar/', views.marcar_entregado, name='marcar_entregado'),
]