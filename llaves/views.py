from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from .models import Llave
from .serializers import LlaveSerializer

@api_view(['GET', 'POST'])
def lista_llaves(request):
    if request.method == 'GET':
        llaves = Llave.objects.all().order_by('-fecha_prestamo')
        serializer = LlaveSerializer(llaves, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = LlaveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def detalle_llave(request, id):
    try:
        llave = Llave.objects.get(id=id)
    except Llave.DoesNotExist:
        return Response({'error': 'Registro no encontrado'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = LlaveSerializer(llave)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = LlaveSerializer(llave, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        llave.delete()
        return Response({'mensaje': 'Registro eliminado'}, status=status.HTTP_204_NO_CONTENT)

@api_view(['PUT'])
def devolver_llave(request, id):
    try:
        llave = Llave.objects.get(id=id)
        llave.devuelta = True
        llave.fecha_devolucion = timezone.now()
        llave.save()
        serializer = LlaveSerializer(llave)
        return Response(serializer.data)
    except Llave.DoesNotExist:
        return Response({'error': 'Registro no encontrado'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
def llaves_prestadas(request):
    llaves = Llave.objects.filter(devuelta=False)
    serializer = LlaveSerializer(llaves, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def llaves_atrasadas(request):
    llaves = Llave.objects.filter(devuelta=False, fecha_limite__lt=timezone.now())
    serializer = LlaveSerializer(llaves, many=True)
    return Response(serializer.data)