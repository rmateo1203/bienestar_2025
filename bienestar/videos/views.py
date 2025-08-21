from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import OperationType, Tutorial, Progress
from .serializers import OperationTypeSerializer, TutorialSerializer, ProgressSerializer


# Create your views here.


class OperationTypeViewSet(viewsets.ModelViewSet):
	queryset = OperationType.objects.all()
	serializer_class = OperationTypeSerializer
	permission_classes = [permissions.IsAuthenticated]


class TutorialViewSet(viewsets.ModelViewSet):
	queryset = Tutorial.objects.select_related("operation_type", "hospital", "department")
	serializer_class = TutorialSerializer
	permission_classes = [permissions.IsAuthenticated]

	def perform_create(self, serializer):
		serializer.save(created_by=self.request.user)


class ProgressViewSet(viewsets.ModelViewSet):
	queryset = Progress.objects.select_related("user", "tutorial")
	serializer_class = ProgressSerializer
	permission_classes = [permissions.IsAuthenticated]

	def get_queryset(self):
		return self.queryset.filter(user=self.request.user)
