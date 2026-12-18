# from perkuliahan.models import (
#     Pertemuan, Kelas, Tugas, Kehadiran, KumpulTugas,
#     Mahasiswa, Dosen,
#     Nilai
# )
from academic.models import DetailKRS
from shared.dto import Result

class KelasService:
    def anggota_kelas(self, kelas_id: int) -> Result:
        
        detail_krs = (
            DetailKRS.objects
            .select_related("krs__mahasiswa")
            .filter(kelas_id=kelas_id)
        )

        return Result(
            is_success=True,
            data=detail_krs,
            messages=["Berhasil mengambil anggota kelas"]
        )