from django import forms
from .models import Appointement

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointement
        fields = ["doctor", "appointment_date", "reason"]
        labels = {
            "doctor": "Docteur",
            "appointment_date": "Date du rdv",
            "reason": "Raison/Motif",
        }
        widgets = {
            "appointment_date": forms.DateInput(
                attrs={"type": "date"},
                format="%Y-%m-%d",
            ),
            "reason": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["appointment_date"].input_formats = ["%Y-%m-%d"]