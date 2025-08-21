from rest_framework import serializers
from .models import OperationType, Tutorial, Progress


class OperationTypeSerializer(serializers.ModelSerializer):
	class Meta:
		model = OperationType
		fields = ["id", "name", "slug", "description"]


class TutorialSerializer(serializers.ModelSerializer):
	operation_type = OperationTypeSerializer(read_only=True)
	operation_type_id = serializers.PrimaryKeyRelatedField(
		queryset=OperationType.objects.all(), source="operation_type", write_only=True
	)

	class Meta:
		model = Tutorial
		fields = [
			"id",
			"title",
			"slug",
			"operation_type",
			"operation_type_id",
			"hospital",
			"department",
			"thumbnail",
			"video_file",
			"description",
			"is_active",
			"created_by",
			"created_at",
			"updated_at",
		]
		read_only_fields = ["created_by", "created_at", "updated_at"]


class ProgressSerializer(serializers.ModelSerializer):
	class Meta:
		model = Progress
		fields = ["id", "user", "tutorial", "last_position_seconds", "completed", "updated_at"]
		read_only_fields = ["updated_at"]