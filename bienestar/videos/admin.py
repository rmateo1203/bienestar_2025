from django.contrib import admin
from .models import OperationType, Tutorial, Progress


@admin.register(OperationType)
class OperationTypeAdmin(admin.ModelAdmin):
	list_display = ("name", "slug")
	search_fields = ("name", "slug")
	prepopulated_fields = {"slug": ("name",)}


@admin.register(Tutorial)
class TutorialAdmin(admin.ModelAdmin):
	list_display = ("title", "operation_type", "hospital", "department", "is_active")
	list_filter = ("operation_type", "hospital", "department", "is_active")
	search_fields = ("title", "description")
	prepopulated_fields = {"slug": ("title",)}


@admin.register(Progress)
class ProgressAdmin(admin.ModelAdmin):
	list_display = ("user", "tutorial", "last_position_seconds", "completed", "updated_at")
	list_filter = ("completed", "updated_at")
	search_fields = ("user__username", "tutorial__title")
