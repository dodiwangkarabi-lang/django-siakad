from django.urls import path

app_name = "perkuliahan_kelas_api"
from . import views

urlpatterns = [
    path("anggota-kelas/<int:kelas_id>/", views.AnggotaKelasApiView.as_view(), name="anggota_kelas"),
]