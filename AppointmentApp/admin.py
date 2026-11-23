from django.contrib import admin
from django.contrib.admin import ModelAdmin
from .models import Appointement

# Register your models here.

@admin.action(description="make them confirmed")
def confirmed_appointment(model, request, queryset):
    queryset.update(status="CONFIRMED")


#admin.site.register(Appointement)

class AppointementAdminPerso(admin.ModelAdmin):
    #inlines = [DocteurPerso]
    actions = [confirmed_appointment]
    list_display = ['reason', 'status', 'appointment_date']
    list_filter = ['status', 'appointment_date']
    list_editable = ['status']
    search_fields = ['reason', 'doctor__username', 'patient__username']
    list_per_page = 2
    ordering = ['-appointment_date']
    fieldsets = (
        ('Description',{
            'fields': ('reason','status')
        }),
        ('Date + Duration',{
            'fields': ('appointment_date','duration_minutes')
        }),
        ('Patients / Docteurs',{
            'fields': ('doctor','patient')
        }),
        ('Planification',{
            'fields': ('created_at','update_at')
        }
    )
    )
    readonly_fields = ['created_at','update_at']

admin.site.register(Appointement, AppointementAdminPerso)