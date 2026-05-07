import datetime

from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Paquete
from .serializers import PaqueteSerializer

# Create your views here.

#===============================
#---------- VISTAS -------------
#===============================
@api_view(['GET', 'POST'])
def lista_paquetes(request):
    if request.method == 'GET':
        paquetes = Paquete.objects.all().order_by('-fecha_recibido')
        serializer = PaqueteSerializer(paquetes, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = PaqueteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#===============================
#---------- DETALLE ------------
#===============================
@api_view(['GET', 'PUT', 'DELETE'])
def detalle_paquete(request, id):
    try:
        paquete = Paquete.objects.get(id=id)
    except Paquete.DoesNotExist:
        return Response({'error': 'Paquete no encontrado'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = PaqueteSerializer(paquete)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = PaqueteSerializer(paquete, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        paquete.delete()
        return Response({'mensaje': 'Paquete eliminado'}, status=status.HTTP_204_NO_CONTENT)

#===============================
#---------- VISTAS -------------
#===============================
@api_view(['GET'])
def paquetes_pendientes(request):
    paquetes = Paquete.objects.filter(estado='pendiente')
    serializer = PaqueteSerializer(paquetes, many=True)
    return Response(serializer.data)

#===============================
#---------- VISTAS -------------
#===============================
@api_view(['PUT'])
def marcar_entregado(request, id):
    try:
        paquete = Paquete.objects.get(id=id)
        paquete.estado = 'entregado'
        paquete.fecha_entregado = datetime.now()
        paquete.save()
        serializer = PaqueteSerializer(paquete)
        return Response(serializer.data)
    except Paquete.DoesNotExist:
        return Response({'error': 'Paquete no encontrado'}, status=status.HTTP_404_NOT_FOUND)
