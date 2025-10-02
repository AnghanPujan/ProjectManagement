from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import User, Project, Task
from .serializers import UserSerializer, ProjectSerializer, TaskSerializer
from .permissions import IsAdmin, IsManager, IsEmployee

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    def get_permissions(self):
        if self.request.method in ['POST', 'PUT', 'DELETE']:
            return [IsAdmin()]
        return [IsAuthenticated()]

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    def get_permissions(self):
        if self.request.user.role == 'admin':
            return [IsAdmin()]
        if self.request.user.role == 'manager':
            return [IsManager()]
        if self.request.user.role == 'employee':
            if self.request.method in ['GET', 'PUT']:
                return [IsEmployee()]
        return [IsAuthenticated()]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'employee':
            return Task.objects.filter(assigned_to=user)
        if user.role == 'manager':
            return Task.objects.all()
        return super().get_queryset()