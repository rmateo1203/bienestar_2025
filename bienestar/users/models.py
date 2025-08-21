from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
	class Role(models.TextChoices):
		ADMIN = "ADMIN", "Administrador"
		SUPERADMIN = "SUPERADMIN", "Super Admin"
		RESIDENT = "RESIDENT", "Residente"
		INTERN = "INTERN", "Interno"
		FELLOW = "FELLOW", "Fellow"
		ATTENDING = "ATTENDING", "Adscripto"
		NURSE = "NURSE", "Enfermería"
		GUEST = "GUEST", "Invitado"

	role = models.CharField("rol", max_length=20, choices=Role.choices, default=Role.GUEST)
	phone_number = models.CharField("teléfono", max_length=20, blank=True)
	# Optional organization relationships, to be linked later to hospitals
	default_hospital = models.ForeignKey(
		"hospitals.Hospital",
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name="default_users",
		verbose_name="hospital por defecto",
	)

	class Meta:
		verbose_name = "Usuario"
		verbose_name_plural = "Usuarios"

	def __str__(self) -> str:
		return f"{self.username} ({self.get_role_display()})"
