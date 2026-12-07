from django.contrib.auth import views as auth_views
from django.shortcuts import redirect
from django.urls import path
from . import views
from .views import ListeDoctorView, ListePatientView, addDoctorView, addPatientView

urlpatterns = [
    path("", lambda req: redirect("listedoctors"), name="indexPage"),
    path("home/<str:name>/", views.home, name="homePage"),

    # LOGIN / LOGOUT
    path("login/", auth_views.LoginView.as_view(template_name="accounts/login.html"), name="login"),
    path("logout/", views.logout_view, name="logout"),

    path("doctors/", ListeDoctorView.as_view(), name="listedoctors"),
    path("doctors/create/", addDoctorView.as_view(), name="addDoctor"),
    path("doctors/<int:id>/", views.detailDoctor, name="doctorsDetails"),
    path("patients/", ListePatientView.as_view(), name="listepatients"),
    path("patients/create/", addPatientView.as_view(), name="addPatient"),
    path("patients/<int:user_id>/rendezvous/", views.MesRdvs.as_view(), name="listeRendezvousbypatient"),
    path("patients/<int:user_id>/rendezvous/create/", views.CreateRdv.as_view(), name="createRDV"),
    path("patients/<int:user_id>/rendezvous/<int:rdv_id>/update/", views.UpdateRdv.as_view(), name="updateRDV"),
    path("patients/<int:user_id>/rendezvous/<int:rdv_id>/delete/", views.DeleteAppointement.as_view(), name="deleteRDVbypatient"),
]