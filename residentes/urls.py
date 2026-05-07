from django.urls import path
from . import views

urlpatterns = [
    path('residentes/', views.lista_residentes, name='lista_residentes'),
    path('residentes/<int:id>/', views.detalle_residente, name='detalle_residente'),
]