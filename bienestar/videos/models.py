from django.db import models
from django.conf import settings


class OperationType(models.Model):
	name = models.CharField("nombre", max_length=200)
	slug = models.SlugField("slug", max_length=200, unique=True)
	description = models.TextField("descripción", blank=True)

	class Meta:
		verbose_name = "Tipo de operación"
		verbose_name_plural = "Tipos de operación"
		ordering = ["name"]

	def __str__(self) -> str:
		return self.name


class Tutorial(models.Model):
	title = models.CharField("título", max_length=255)
	slug = models.SlugField("slug", max_length=255, unique=True)
	operation_type = models.ForeignKey(OperationType, verbose_name="tipo de operación", on_delete=models.PROTECT, related_name="tutorials")
	hospital = models.ForeignKey("hospitals.Hospital", verbose_name="hospital", on_delete=models.CASCADE, related_name="tutorials")
	department = models.ForeignKey("hospitals.Department", verbose_name="departamento", on_delete=models.SET_NULL, null=True, blank=True, related_name="tutorials")
	thumbnail = models.ImageField("miniatura", upload_to="thumbnails/", blank=True)
	video_file = models.FileField("video", upload_to="videos/")
	description = models.TextField("descripción", blank=True)
	is_active = models.BooleanField("activo", default=True)
	created_by = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="creado por", on_delete=models.SET_NULL, null=True, related_name="created_tutorials")
	created_at = models.DateTimeField("creado", auto_now_add=True)
	updated_at = models.DateTimeField("actualizado", auto_now=True)

	class Meta:
		verbose_name = "Tutorial"
		verbose_name_plural = "Tutoriales"
		ordering = ["title"]

	def __str__(self) -> str:
		return self.title


class Progress(models.Model):
	user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="usuario", on_delete=models.CASCADE, related_name="tutorial_progress")
	tutorial = models.ForeignKey(Tutorial, verbose_name="tutorial", on_delete=models.CASCADE, related_name="progress")
	last_position_seconds = models.PositiveIntegerField("última posición (s)", default=0)
	completed = models.BooleanField("completado", default=False)
	updated_at = models.DateTimeField("actualizado", auto_now=True)

	class Meta:
		verbose_name = "Progreso"
		verbose_name_plural = "Progresos"
		unique_together = (("user", "tutorial"),)

	def __str__(self) -> str:
		return f"{self.user} - {self.tutorial} ({self.last_position_seconds}s)"
