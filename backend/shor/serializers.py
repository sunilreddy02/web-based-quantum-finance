from rest_framework import serializers
from .models import Shor

class ShorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shor
        fields = '__all__'
