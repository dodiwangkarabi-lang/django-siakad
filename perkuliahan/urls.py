from django.urls import include, path

app_name = "perkuliahan"

urlpatterns = [
    path("kelas-api/", include("perkuliahan.kelas.api.urls", namespace="perkuliahan_kelas_api")),
    path("tugas-api/", include("perkuliahan.tugas.api.urls", namespace="perkuliahan_tugas_api")),
    path("nilai-api/", include("perkuliahan.penilaian.api.urls", namespace="perkuliahan_penilaian_api"))
]