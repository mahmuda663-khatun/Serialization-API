from rest_framework import serializers
from myapp.models import studentModel

class studentSerializer(serializers.ModelSerializer):
    class Meta:
        model = studentModel
        fields = '__all__'