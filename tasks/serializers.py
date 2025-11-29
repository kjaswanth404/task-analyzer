# tasks/serializers.py
from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    """
    Serializer for the Task model. 
    It converts Task model instances to JSON and vice versa.
    """
    class Meta:
        model = Task
        fields = '__all__'  # Include all fields from the Task model