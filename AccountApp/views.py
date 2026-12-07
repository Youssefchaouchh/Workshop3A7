from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointement
from .models import Doctor, Patient

def home(req, name):
    return HttpResponse(f"Hello, {name}!")

def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("login")
    return render(request, "accounts/logout.html")

class ListeDoctorView(LoginRequiredMixin, ListView):
    login_url = 'login'
    model = Doctor
    template_name = "accounts/liste.html"
    context_object_name = "doctors"

class addDoctorView(LoginRequiredMixin, CreateView):
    login_url = 'login'
    model = Doctor
    template_name = "accounts/form.html"
    fields = ["username", "first_name", "last_name", "email", "phone", "licence_number", "specialities", "password"]
    success_url = reverse_lazy("listedoctors")

    def form_valid(self, form):
        self.object = form.save(commit=False)
        password = form.cleaned_data.get("password")
        if password:
            self.object.set_password(password)
        self.object.save()
        form.save_m2m()
        return HttpResponseRedirect(self.get_success_url())

class addPatientView(LoginRequiredMixin, CreateView):
    login_url = 'login'
    model = Patient
    template_name = "accounts/form.html"
    fields = ["username", "first_name", "last_name", "email", "phone", "national_id", "birth_date", "password"]
    success_url = reverse_lazy("listepatients")

    def form_valid(self, form):
        self.object = form.save(commit=False)
        password = form.cleaned_data.get("password")
        if password:
            self.object.set_password(password)
        self.object.save()
        form.save_m2m()
        return HttpResponseRedirect(self.get_success_url())

@login_required(login_url='login')
def detailDoctor(req, id):
    doctor = get_object_or_404(Doctor, pk=id)
    liste_app = doctor.appointements.all()
    return render(
        req,
        "accounts/detail_docteur.html",
        {"doctor": doctor, "appointements": liste_app},
    )

class ListePatientView(LoginRequiredMixin, ListView):
    login_url = 'login'
    model = Patient
    template_name = "accounts/liste_patient.html"
    context_object_name = "patients"

class CreateRdv(LoginRequiredMixin, CreateView):
    login_url = 'login'
    model = Appointement
    form_class = AppointmentForm
    template_name = "accounts/rdv_patient_form.html"

    def form_valid(self, form):
        form.instance.patient_id = self.kwargs["user_id"]
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy(
            "listeRendezvousbypatient",
            kwargs={"user_id": self.kwargs["user_id"]},
        )

class MesRdvs(LoginRequiredMixin, ListView):
    login_url = 'login'
    context_object_name = "listerendezvous"
    template_name = "accounts/Rendezvousbypatient.html"

    def get_queryset(self):
        self.patient = get_object_or_404(Patient, pk=self.kwargs["user_id"])
        return Appointement.objects.filter(patient=self.patient).select_related("doctor")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["patient"] = self.patient
        return context

class UpdateRdv(LoginRequiredMixin, UpdateView):
    login_url = 'login'
    model = Appointement
    form_class = AppointmentForm
    pk_url_kwarg = "rdv_id"
    template_name = "accounts/rdv_patient_form.html"

    def get_success_url(self):
        return reverse_lazy(
            "listeRendezvousbypatient",
            kwargs={"user_id": self.object.patient_id},
        )

class DeleteAppointement(LoginRequiredMixin, DeleteView):
    login_url = 'login'
    model = Appointement
    pk_url_kwarg = "rdv_id"
    template_name = "accounts/confirm_rdv.html"

    def get_success_url(self):
        return reverse_lazy(
            "listeRendezvousbypatient",
            kwargs={"user_id": self.object.patient_id},
        )