# from perkuliahan.models import (
#     Pertemuan, Kelas, Tugas, Kehadiran, KumpulTugas,
#     Mahasiswa, Dosen,
#     Nilai
# )
from perkuliahan.models import (
    KumpulTugas, Tugas, Mahasiswa, PenilaianTambahan, Pertemuan, Kelas
)

from academic.models import DetailKRS
from shared.dto import Result
from django.db.models import Sum

from . import dto

class PenilaianTambahanService:
    
    def total_nilai_tambahan(self, *, mahasiswa_id: int, kelas_id: int) -> Result:
        mahasiswa = (
            Mahasiswa.objects
            .filter(id=mahasiswa_id).first()
        )
        if not mahasiswa:
            return Result(is_success=False, errors={"mahasiswa": ["mahasiswa tidak ditemukan"]})
        kelas = Kelas.objects.filter(id=kelas_id).first()
        if not kelas:
            return Result(is_success=False, errors={"kelas": ["kelas tidak ditemukan"]})
        
        total = (
            PenilaianTambahan.objects
            .filter(
                mahasiswa__id=mahasiswa_id,
                pertemuan__kelas__id=kelas_id
            )
            .aggregate(
                total_point=Sum("point")
            )
        )
        return Result(is_success=True, data=total)
    
    def penilaian_tambahan_list(self, *, kelas_id: int) -> Result:
        kelas = Kelas.objects.filter(id=kelas_id).first()
        
        penilaian_tambahan_list = (
            PenilaianTambahan.objects
            .filter(
                pertemuan__kelas__id=kelas.id
            )
            .order_by('-created_at')
        )
        
        if not kelas:
            return Result(is_success=False, errors={"kelas": ["kelas tidak ditemukan"]})
        return Result(is_success=True, data=penilaian_tambahan_list)
    
    def create_penilaian_tambahan(self, *, data:dto.PenilaianTambahanCreateDTO) -> Result:
        pertemuan = Pertemuan.objects.filter(id=data.pertemuan_id).first()
        if not pertemuan:
            return Result(is_success=False, errors={"pertemuan": ["pertemuan tidak ditemukan"]})
        mahasiswa = Mahasiswa.objects.filter(id=data.mahasiswa_id).first()
        if not mahasiswa:
            return Result(is_success=False, errors={"mahasiswa": ["mahasiswa tidak ditemukan"]})
        
        PenilaianTambahan.objects.create(
            pertemuan=pertemuan,
            mahasiswa=mahasiswa,
            point=data.point,
            keterangan=data.keterangan
        )
        return Result(is_success=True, messages="berhasil")
    
    def delete_penilaian_tambahan(self, penilaian_tambahan_id:int) -> Result:
        penilaian_tambahan = PenilaianTambahan.objects.filter(id=penilaian_tambahan_id).first()
        if not penilaian_tambahan:
            return Result(is_success=False, errors={"penilaian_tambahan": ["tidak ditemukan"]})
        
        penilaian_tambahan.delete()
        return Result(is_success=True, messages="berhasil dihapus")