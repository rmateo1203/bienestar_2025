from django.db import models


class State(models.Model):
	name = models.CharField("nombre", max_length=100, unique=True)
	code = models.CharField("código", max_length=10, unique=True)

	class Meta:
		verbose_name = "Estado"
		verbose_name_plural = "Estados"
		ordering = ["name"]

	def __str__(self) -> str:
		return self.name


class Hospital(models.Model):
	name = models.CharField("nombre", max_length=255)
	slug = models.SlugField("slug", max_length=255, unique=True)
	state = models.ForeignKey(State, verbose_name="estado", on_delete=models.PROTECT, related_name="hospitals")
	city = models.CharField("ciudad", max_length=120, blank=True)
	address = models.CharField("dirección", max_length=255, blank=True)
	is_active = models.BooleanField("activo", default=True)

	class Meta:
		verbose_name = "Hospital"
		verbose_name_plural = "Hospitales"
		unique_together = (("name", "state"),)
		ordering = ["name"]

	def __str__(self) -> str:
		return f"{self.name} ({self.state})"


class Department(models.Model):
	name = models.CharField("nombre", max_length=120)
	hospital = models.ForeignKey(Hospital, verbose_name="hospital", on_delete=models.CASCADE, related_name="departments")

	class Meta:
		verbose_name = "Departamento"
		verbose_name_plural = "Departamentos"
		unique_together = (("name", "hospital"),)
		ordering = ["hospital__name", "name"]

	def __str__(self) -> str:
		return f"{self.name} - {self.hospital.name}"
