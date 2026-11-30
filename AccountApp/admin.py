from django.contrib import admin

from AppointmentApp.models import Appointement
from .models import *
from AccountApp.models import User
from django.contrib.auth.admin import UserAdmin
# Register your models here.

#admin.site.register(User)
@admin.register(User)
class UserAdminPerso(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations", {"fields": ("first_name", "last_name", "email")}),
    )

#class AppointmentStacked(admin.StackedInline):

class AppointmentStacked(admin.TabularInline):
    model = Appointement
    extra = 1

class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointmentStacked,]
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)

admin.site.register(Speciality)
admin.site.register(Doctor, DoctorPersoClass)
admin.site.register(Patient)

