from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from .models import Visita
from .serializers import VisitaSerializer

@api_view(['GET', 'POST'])
def lista_visitas(request):
    if request.method == 'GET':
        visitas = Visita.objects.all().order_by('-fecha_entrada')
        serializer = VisitaSerializer(visitas, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = VisitaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def detalle_visita(request, id):
    try:
        visita = Visita.objects.get(id=id)
    except Visita.DoesNotExist:
        return Response({'error': 'Visita no encontrada'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = VisitaSerializer(visita)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = VisitaSerializer(visita, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        visita.delete()
        return Response({'mensaje': 'Visita eliminada'}, status=status.HTTP_204_NO_CONTENT)

@api_view(['PUT'])
def registrar_salida(request, id):
    try:
        visita = Visita.objects.get(id=id)
        visita.fecha_salida = timezone.now()
        visita.estado = 'fuera'
        visita.save()
        serializer = VisitaSerializer(visita)
        return Response(serializer.data)
    except Visita.DoesNotExist:
        return Response({'error': 'Visita no encontrada'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
def visitas_dentro(request):
    visitas = Visita.objects.filter(estado='dentro')
    serializer = VisitaSerializer(visitas, many=True)
    return Response(serializer.data)


