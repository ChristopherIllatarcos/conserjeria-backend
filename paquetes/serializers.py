from rest_framework import serializers
from .models import Paquete
from residentes.models import Residente

class PaqueteSerializer(serializers.ModelSerializer):
    destinatario_nombre = serializers.SerializerMethodField()
    
    class Meta:
        model = Paquete
        fields = '__all__'
    
    def get_destinatario_nombre(self, obj):
        return f"{obj.destinatario.nombre} {obj.destinatario.apellido}"