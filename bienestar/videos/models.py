from django.db import models
from django.conf import settings


class OperationType(models.Model):
	name = models.CharField(max_length=200)
	slug = models.SlugField(max_length=200, unique=True)
	description = models.TextField(blank=True)

	class Meta:
		verbose_name = "Tipo de operación"
		verbose_name_plural = "Tipos de operación"
		ordering = ["name"]

	def __str__(self) -> str:
		return self.name


class Tutorial(models.Model):
	title = models.CharField(max_length=255)
	slug = models.SlugField(max_length=255, unique=True)
	operation_type = models.ForeignKey(OperationType, on_delete=models.PROTECT, related_name="tutorials")
	hospital = models.ForeignKey("hospitals.Hospital", on_delete=models.CASCADE, related_name="tutorials")
	department = models.ForeignKey("hospitals.Department", on_delete=models.SET_NULL, null=True, blank=True, related_name="tutorials")
	thumbnail = models.ImageField(upload_to="thumbnails/", blank=True)
	video_file = models.FileField(upload_to="videos/")
	description = models.TextField(blank=True)
	is_active = models.BooleanField(default=True)
	created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name="created_tutorials")
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		verbose_name = "Tutorial"
		verbose_name_plural = "Tutoriales"
		ordering = ["title"]

	def __str__(self) -> str:
		return self.title


class Progress(models.Model):
	user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="tutorial_progress")
	tutorial = models.ForeignKey(Tutorial, on_delete=models.CASCADE, related_name="progress")
	last_position_seconds = models.PositiveIntegerField(default=0)
	completed = models.BooleanField(default=False)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		verbose_name = "Progreso"
		verbose_name_plural = "Progresos"
		unique_together = (("user", "tutorial"),)

	def __str__(self) -> str:
		return f"{self.user} - {self.tutorial} ({self.last_position_seconds}s)"
