# tasks/views.py
from rest_framework import viewsets
from .models import Task
from .serializers import TaskSerializer
from .scoring import calculate_priority_score  # We will implement this later

class TaskViewSet(viewsets.ModelViewSet):
    """
    A ViewSet for viewing and editing Task instances.
    Provides CRUD functionality: List, Create, Retrieve, Update, Destroy.
    """
    # Specify the data source (query for all tasks)
    queryset = Task.objects.all().order_by('priority_score')

    # Specify the serializer to use for data conversion
    serializer_class = TaskSerializer

    # Custom logic before saving an object (Used for priority scoring)
    def perform_create(self, serializer):
        # Calculate the score for the new task
        data = serializer.validated_data
        data['priority_score'] = calculate_priority_score(data)

        # Save the task with the calculated score
        serializer.save(priority_score=data['priority_score'])

    def perform_update(self, serializer):
        # Recalculate the score if relevant fields have changed
        data = serializer.validated_data
        data['priority_score'] = calculate_priority_score(data)

        # Save the updated task
        serializer.save(priority_score=data['priority_score'])