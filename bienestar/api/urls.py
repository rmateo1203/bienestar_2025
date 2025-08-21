from django.urls import path, include
from rest_framework.routers import DefaultRouter
from videos.views import OperationTypeViewSet, TutorialViewSet, ProgressViewSet

router = DefaultRouter()
router.register(r'operation-types', OperationTypeViewSet, basename='operation-type')
router.register(r'tutorials', TutorialViewSet, basename='tutorial')
router.register(r'progress', ProgressViewSet, basename='progress')

urlpatterns = [
]

urlpatterns += router.urls