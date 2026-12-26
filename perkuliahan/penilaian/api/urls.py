from django.urls import path

app_name = "perkuliahan_penilaian_api"
from . import views

urlpatterns = [
    path("create-nilai-tambah/", views.PenilaianTambahanCreateAPIView.as_view(), name="create_penilaian_tambahan"),
    path("nilai-tambahan/<int:kelas_id>/", views.PenilaianTambahanListAPIView.as_view(), name="nilai_tambaan_list"),
    path("delete-nilai-tambah/<int:penilaian_tambahan_id>/", views.PenilaianTambahanDeleteAPIView.as_view(), name="delete_penilaian_tambahan"),
    path("total-point-tambahan-mahasiswa/<int:mahasiswa_id>/<int:kelas_id>/", views.TotalPointTambahanMasiswaAPIView.as_view(), name="total_point_tambahan_mahasiswa"),
    path("total-point-tambahan/<int:kelas_id>/", views.TotalPointTambahanAPIView.as_view(), name="total_point_tambahan"),
    path("nilai-akhir-mahasiswa/<int:kelas_id>/", views.NilaiAkhirAPIView.as_view(), name="nilai_akhir_mahasiswa"),
    path("nilai-akhir-saya/<int:kelas_id>/", views.NilaiAkhirSayaAPIView.as_view(), name="nilai_akhir_saya"),
]