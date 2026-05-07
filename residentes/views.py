from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Residente
from .serializers import ResidenteSerializer

# Create your views here.

#===============================
#---------- VISTAS --------------
#===============================
@api_view(['GET', 'POST'])
def lista_residentes(request):
    if request.method == 'GET':
        residentes = Residente.objects.all().order_by('-fecha_registro')
        serializer = ResidenteSerializer(residentes, many=True)
        return Response(serializer.data)
        #return Response(serializer.data, status=status.HTTP_200_OK)
         
    elif request.method == 'POST': 
        serializer = ResidenteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#===============================
#---------- DETALLE ------------
#===============================
@api_view(['GET', 'PUT', 'DELETE'])
def detalle_residente(request, id):
    try:
        residente = Residente.objects.get(id=id)
    except Residente.DoesNotExist:
        return Response({'error': 'Residente no encontrado'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = ResidenteSerializer(residente)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = ResidenteSerializer(residente, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        residente.delete()
        return Response({'mensaje': 'Residente eliminado'}, status=status.HTTP_204_NO_CONTENT)