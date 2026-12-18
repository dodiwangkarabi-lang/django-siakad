from rest_framework import serializers
from academic.models import DetailKRS, Mahasiswa, KRS
from perkuliahan.models import (
    Tugas,
    Pertemuan,
    Kelas
)

class MahasiswaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mahasiswa
        # fields = '__all__'
        exclude = ["prodi", "user"]
        
class KRSSerializer(serializers.ModelSerializer):
    mahasiswa = MahasiswaSerializer(read_only=True)
    class Meta:
        model = KRS
        fields = '__all__'
        

class AnggotaKelasSerializer(serializers.ModelSerializer):
    krs = KRSSerializer(read_only=True)
    class Meta:
        model = DetailKRS
        # fields = "__all__"
        exclude=["kelas"]
        
class KirimTugasByDosenSerialzer(serializers.Serializer):
    # tugas_id=serializers.IntegerField()
    mahasiswa_id=serializers.IntegerField()
    url=serializers.CharField(max_length=200)
    keterangan=serializers.CharField(max_length=200)
    
class PertemuanSerilaizer(serializers.ModelSerializer):
    
    class Meta:
        model=Pertemuan
        fields="__all__"
    
class TugasDetailSerializer(serializers.ModelSerializer):
    pertemuan = PertemuanSerilaizer(read_only=True)
    
    class Meta:
        model=Tugas
        fields = "__all__"