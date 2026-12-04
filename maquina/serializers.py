from rest_framework import serializers
from .models import Equipo, Mantenimiento


class EquipoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipo
        fields = [
            "id_equipo",
            "marca",
            "ubicacion",
            "categoria",
            "numero_serie",
            "estado"
        ]



