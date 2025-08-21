from django.contrib import admin
from .models import State, Hospital, Department


@admin.register(State)
class StateAdmin(admin.ModelAdmin):
	list_display = ("name", "code")
	search_fields = ("name", "code")


@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
	slug_fieldsets = (('Slug', {'fields': ('slug',)}),)
	list_display = ("name", "state", "city", "is_active")
	list_filter = ("state", "is_active")
	search_fields = ("name", "city")
	prepopulated_fields = {"slug": ("name",)}


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
	list_display = ("name", "hospital")
	list_filter = ("hospital",)
	search_fields = ("name", "hospital__name")
