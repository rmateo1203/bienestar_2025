from django.db import models


class State(models.Model):
	name = models.CharField(max_length=100, unique=True)
	code = models.CharField(max_length=10, unique=True)

	class Meta:
		verbose_name = "Estado"
		verbose_name_plural = "Estados"
		ordering = ["name"]

	def __str__(self) -> str:
		return self.name


class Hospital(models.Model):
	name = models.CharField(max_length=255)
	slug = models.SlugField(max_length=255, unique=True)
	state = models.ForeignKey(State, on_delete=models.PROTECT, related_name="hospitals")
	city = models.CharField(max_length=120, blank=True)
	address = models.CharField(max_length=255, blank=True)
	is_active = models.BooleanField(default=True)

	class Meta:
		verbose_name = "Hospital"
		verbose_name_plural = "Hospitales"
		unique_together = (("name", "state"),)
		ordering = ["name"]

	def __str__(self) -> str:
		return f"{self.name} ({self.state})"


class Department(models.Model):
	name = models.CharField(max_length=120)
	hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name="departments")

	class Meta:
		verbose_name = "Departamento"
		verbose_name_plural = "Departamentos"
		unique_together = (("name", "hospital"),)
		ordering = ["hospital__name", "name"]

	def __str__(self) -> str:
		return f"{self.name} - {self.hospital.name}"
