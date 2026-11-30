from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from .models import Doctor


def home(req, name):
    return HttpResponse(f"Hello, {name}!")


def ListDoctors(req):
    liste = Doctor.objects.all()
    return render(req, "accounts/liste.html", {"doctors": liste})


class ListeDoctorView(ListView):
    model = Doctor
    template_name = "accounts/liste.html"
    context_object_name = "doctors"


class addDoctorView(CreateView):
    model = Doctor
    template_name = "accounts/form.html"
    fields = "__all__"
    success_url = reverse_lazy("listedoctors")

    def form_valid(self, form):
        form.instance.set_password(form.cleaned_data["password"])
        return super().form_valid(form)


def detailDoctor(req, id):
    doctor = get_object_or_404(Doctor, pk=id)
    liste_app = doctor.appointements.all()
    return render(
        req,
        "accounts/detail_docteur.html",
        {"doctor": doctor, "appointements": liste_app},
    )