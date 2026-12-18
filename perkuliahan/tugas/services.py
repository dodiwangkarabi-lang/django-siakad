# from perkuliahan.models import (
#     Pertemuan, Kelas, Tugas, Kehadiran, KumpulTugas,
#     Mahasiswa, Dosen,
#     Nilai
# )
from perkuliahan.models import (
    KumpulTugas, Tugas, Mahasiswa
)

from academic.models import DetailKRS
from shared.dto import Result

from . import dto

class TugasService:
    def detail_tugas(self, *, tugas_id: int) -> Result:
        tugas = Tugas.objects.filter(id=tugas_id).first()
        if not tugas:
            return Result(is_success=False, errors={"tugas": ["tugas tidak ditemukan"]})
        return Result(is_success=True, data=tugas, messages="berhasil")
    
    def kirim_tugas(self, *, tugas_id:int, data:dto.KirimTugasDTO) -> Result:
        tugas = Tugas.objects.filter(id=tugas_id).first()
        if not tugas:
            return Result(is_success=False, errors={"tugas": ["tugas tidak ditemukan"]})
        mahasiswa = Mahasiswa.objects.filter(id=data.mahasiswa_id).first()
        if not mahasiswa:
            return Result(is_success=False, errors={"mahasiswa": ["mahasiswa tidak ditemukan"]})
        
        KumpulTugas.objects.update_or_create(
            mahasiswa=mahasiswa,
            tugas=tugas,
            
            defaults={
                "url": data.keterangan,
                "keterangan": data.keterangan
            }
            
        )
        return Result(is_success=True, messages="berhasil")