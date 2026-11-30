from django.shortcuts import redirect
from django.urls import path
from . import views
from .views import ListeDoctorView, addDoctorView

urlpatterns = [
    path("", lambda req: redirect("listedoctors"), name="indexPage"),
    path("home/<str:name>/", views.home, name="homePage"),
    path("doctors/", ListeDoctorView.as_view(), name="listedoctors"),
    path("doctors/create/", addDoctorView.as_view(), name="addDoctor"),
    path("doctors/<int:id>/", views.detailDoctor, name="doctorsDetails"),
]