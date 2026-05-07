from django.urls import path
from . import views

urlpatterns = [
    path('llaves/', views.lista_llaves, name='lista_llaves'),
    path('llaves/<int:id>/', views.detalle_llave, name='detalle_llave'),
    path('llaves/<int:id>/devolver/', views.devolver_llave, name='devolver_llave'),
    path('llaves/prestadas/', views.llaves_prestadas, name='llaves_prestadas'),
    path('llaves/atrasadas/', views.llaves_atrasadas, name='llaves_atrasadas'),
]