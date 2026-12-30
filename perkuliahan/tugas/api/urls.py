from django.urls import path

app_name = "perkuliahan_tugas_api"
from . import views

urlpatterns = [
    path("kirim-tugas-by-dosen/<int:tugas_id>/", views.KirimTugasByDosenAPIView.as_view(), name="kirim_tugas_by_dosen"),
    path("detail-tugas/<int:tugas_id>/", views.TugasDetailAPIView.as_view(), name="detail_tugas"),
    path("hapus-tugas-yangdikukumpl/<int:kumpul_tugas_id>/", views.HapusTugasyangDikumpulApiView.as_view(), name="hapus_tugas_yangdikumpul"),
]