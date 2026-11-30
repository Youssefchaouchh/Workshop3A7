from django.contrib import admin
from django.contrib.admin import ModelAdmin
from django.utils import timezone
from .models import Appointement

# Register your models here.

class date_appointment_filter(admin.SimpleListFilter):
    title = "date du rdv"
    parameter_name = "filter"


    def lookups(self, request, model_admin):
        return (
            ("today", "Today"),
            ("upcoming", "Upcoming"),
            ("week", "This Week"),
        )


    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == "today":
            return queryset.filter(appointment_date__date=today)
        elif self.value() == "upcoming":
            return queryset.filter(appointment_date__gt=today)
        elif self.value() == "week":
            start = today - timezone.timedelta(days=today.weekday())
            end = start + timezone.timedelta(days=6)
            return queryset



@admin.action(description="make them confirmed")
def confirmed_appointment(model, request, queryset):
    queryset.update(status="CONFIRMED")


#admin.site.register(Appointement)

class AppointementAdminPerso(admin.ModelAdmin):
    #inlines = [DocteurPerso]
    actions = [confirmed_appointment]
    list_display = ['reason', 'status', 'appointment_date']
    list_filter = ['status', 'appointment_date', date_appointment_filter]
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