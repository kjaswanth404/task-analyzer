# backend/urls.py (The project's main URL file)
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # This line tells Django: when a request comes to '/api/tasks/', look in 'tasks.urls'
    path('api/tasks/', include('tasks.urls')),
]