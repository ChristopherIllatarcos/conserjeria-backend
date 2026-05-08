from django.urls import path
from . import views

urlpatterns = [
    path('visitas/', views.lista_visitas, name='lista_visitas'),
    path('visitas/<int:id>/', views.detalle_visita, name='detalle_visita'),
    path('visitas/<int:id>/salida/', views.registrar_salida, name='registrar_salida'),
    path('visitas/dentro/', views.visitas_dentro, name='visitas_dentro'),
]