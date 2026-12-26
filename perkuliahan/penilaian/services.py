# from perkuliahan.models import (
#     Pertemuan, Kelas, Tugas, Kehadiran, KumpulTugas,
#     Mahasiswa, Dosen,
#     Nilai
# )
from perkuliahan.models import (
    KumpulTugas, Tugas, Mahasiswa, PenilaianTambahan, Pertemuan, Kelas,
    Nilai
)

from academic.models import DetailKRS
from shared.dto import Result
from django.db.models import Sum

from . import dto
from django.db.models import (
    Sum, FloatField, F, Q, Value, Subquery, IntegerField, CharField, OuterRef,
    ExpressionWrapper
)
from django.db.models.functions import (
    Greatest, Least, Coalesce
)

class NilaiAkhirService:
    
    def get_nilai_akhir_by_user(self, user, kelas_id: int) -> Result:
        
        kelas = Kelas.objects.filter(id=kelas_id).first()
        if not kelas:
            return Result(is_success=False, errors={"kelas": ["kelas tidak ditemukan"]})
        
        # subquery
        total_point_tambahan_subquery = (
            Mahasiswa.objects
            .filter(
                krs__detail__kelas__id=kelas_id,
                id=OuterRef("pk")
            )
            .annotate(
                total_point_tambahan=Coalesce(
                    Sum(
                        F("penilaiantambahan__point"),
                        filter=Q(penilaiantambahan__pertemuan__kelas__id=kelas_id),
                        output_field=FloatField(),
                    ),
                    0.0,
                    output_field=FloatField(),
                )
            )
            .values("total_point_tambahan")[:1]
        )
        
        # 1. Hitung total bobot maksimal dari semua tugas di kelas tersebut
        total_bobot_kelas = (
            Tugas.objects
            .filter(pertemuan__kelas__id=kelas_id)
            .aggregate(total=Coalesce(Sum("bobot"), 1.0, output_field=FloatField()))["total"]
        )

        # 2. Query mahasiswa dengan filter spesifik ke kelas_id dan user
        mahasiswa = (
            Mahasiswa.objects
            .filter(krs__detail__kelas__id=kelas_id, user=user)
            .distinct()
            .annotate(
                nilai_tambahan=Coalesce(
                    Subquery(total_point_tambahan_subquery, output_field=FloatField()),
                    0.0,
                    output_field=FloatField()
                ),
                total_skor_berbobot=Coalesce(
                    Sum(
                        F("kumpultugas__tugas__bobot") * F("kumpultugas__nilai__nilai") / Value(100, output_field=FloatField()),
                        filter=Q(kumpultugas__tugas__pertemuan__kelas__id=kelas_id),
                        output_field=FloatField(),
                    ),
                    0.0,
                    output_field=FloatField(),
                )
            )
            .annotate(
                na=((F("total_skor_berbobot") + F("nilai_tambahan")) / Value(total_bobot_kelas, output_field=FloatField()) * Value(100, output_field=FloatField())),
                nilai_akhir=Least(
                    Greatest(F("na"), Value(0, output_field=FloatField())),
                    Value(100, output_field=FloatField())
                )
            )
            .first()
        )
        
        return Result(is_success=True, data=mahasiswa)
    
    def get_nilai_akhir(self, *, kelas_id: int) -> Result:
        
        kelas = Kelas.objects.filter(id=kelas_id).first()
        if not kelas:
            return Result(is_success=False, errors={"kelas": ["kelas tidak ditemukan"]})
        
        # 1. Hitung total bobot dari semua tugas kelas
        total_bobot_kelas = (
            Tugas.objects
            .filter(pertemuan__kelas__id=kelas_id)
            .aggregate(total=Coalesce(Sum("bobot"), 1.0, output_field=FloatField()))["total"]
        )
        
        # sub query
        total_tertimbang_subquery = (
            Mahasiswa.objects
            .filter(
                krs__detail__kelas__id=kelas_id,
                id=OuterRef("pk")
            )
            .annotate(
                total_skor_berbobot=Coalesce(
                    Sum(
                        F("kumpultugas__tugas__bobot") * F("kumpultugas__nilai__nilai") / Value(100, output_field=FloatField()),  # 1 itu 100
                        filter=Q(kumpultugas__tugas__pertemuan__kelas__id=kelas_id),
                        output_field=FloatField(),
                    ),
                    0.0,
                    output_field=FloatField(),
                )
            )
            .values("total_skor_berbobot")[:1]
        )
        
        total_point_tambahan_subquery = (
            Mahasiswa.objects
            .filter(
                krs__detail__kelas__id=kelas_id,
                id=OuterRef("pk")
            )
            .annotate(
                total_point_tambahan=Coalesce(
                    Sum(
                        F("penilaiantambahan__point"),
                        filter=Q(penilaiantambahan__pertemuan__kelas__id=kelas_id),
                        output_field=FloatField(),
                    ),
                    0.0,
                    output_field=FloatField(),
                )
            )
            .values("total_point_tambahan")[:1]
        )
        
        nilai_subquery = (
            Nilai.objects
            .filter(kumpul_tugas__mahasiswa=OuterRef("pk"))
            .order_by()
            .values("kumpul_tugas__mahasiswa")
            .annotate(total=Sum("nilai"))
            .values("total")[:1]
        )

        bonus_subquery = (
            PenilaianTambahan.objects
            .filter(mahasiswa=OuterRef("pk"))
            .order_by()
            .values("mahasiswa")
            .annotate(total=Sum("point"))
            .values("total")[:1]
        )

        # 2. Query mahasiswa dengan filter spesifik ke kelas_id
        mahasiswa_list = (
            Mahasiswa.objects
            .filter(krs__detail__kelas__id=kelas_id)
            .annotate(
                total=Coalesce(
                    Subquery(nilai_subquery, output_field=FloatField()),
                    Value(0.0)
                ),
                total_bonus=Coalesce(
                    Subquery(bonus_subquery, output_field=FloatField()),
                    Value(0.0)
                ),
                total_point=Least(
                    Greatest(F("total") + F("total_bonus"), Value(0, output_field=FloatField())),
                    Value(100, output_field=FloatField())
                ),
                s1=Coalesce(Subquery(total_tertimbang_subquery), 0.0),
                s2=Value(total_bobot_kelas, output_field=FloatField()),
                s3=Coalesce(Subquery(total_point_tambahan_subquery), 0.0),
                na=ExpressionWrapper(
                    ((F("s1") + F("s3")) / F("s2") * Value(100, output_field=FloatField())),
                    output_field=FloatField(),
                ),
                
                nilai_akhir=Least(
                    Greatest(F("na"), Value(0, output_field=FloatField())),
                    Value(100, output_field=FloatField())
                ),
                
                
            )
            # .distinct()
            # .annotate(
            #     total_skor_berbobot=Coalesce(
            #         Sum(
            #             F("kumpultugas__tugas__bobot") * F("kumpultugas__nilai__nilai"),
            #             filter=Q(kumpultugas__tugas__pertemuan__kelas__id=kelas_id),
            #             output_field=FloatField(),
            #         ),
            #         0.0,
            #         output_field=FloatField(),
            #     )
            # )
            # .annotate(
            #     nilai_akhir=F("total_skor_berbobot") / Value(total_bobot_kelas, output_field=FloatField())
            # )
        ).order_by("nama")
        
        # for mahasiswa in mahasiswa_list:
        #     print(mahasiswa.nim, mahasiswa.nama, mahasiswa.s3, mahasiswa.s1, mahasiswa.s2, mahasiswa.nilai_akhir)
        
        return Result(is_success=True, data=mahasiswa_list)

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