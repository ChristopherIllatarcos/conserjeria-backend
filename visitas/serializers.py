from rest_framework import serializers
from .models import Visita
from residentes.models import Residente

class VisitaSerializer(serializers.ModelSerializer):
    residente_nombre = serializers.SerializerMethodField()
    residente_depto = serializers.SerializerMethodField()
    
    class Meta:
        model = Visita
        fields = '__all__'
    
    def get_residente_nombre(self, obj):
        return f"{obj.residente.nombre} {obj.residente.apellido}"
    
    def get_residente_depto(self, obj):
        return f"Torre {obj.residente.torre} - Depto {obj.residente.numero_depto}"