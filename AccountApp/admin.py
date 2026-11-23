from django.contrib import admin

from AppointmentApp.models import Appointement
from .models import *
from AccountApp.models import User

# Register your models here.

admin.site.register(User)

#class AppointmentStacked(admin.StackedInline):

class AppointmentStacked(admin.TabularInline):
    model = Appointement
    extra = 1

class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointmentStacked,]

admin.site.register(Speciality)
admin.site.register(Doctor, DoctorPersoClass)
admin.site.register(Patient)

