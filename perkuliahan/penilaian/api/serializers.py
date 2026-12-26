from rest_framework import serializers
# from academic.models import DetailKRS, Mahasiswa, KRS
from perkuliahan.models import PenilaianTambahan, Mahasiswa

class NilaiAkhirMahasiswaSerializer(serializers.Serializer):
    id=serializers.IntegerField()
    nama=serializers.CharField()
    nim=serializers.CharField()
    nilai_akhir=serializers.FloatField()

# class MahasiswaSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Mahasiswa
#         # fields = '__all__'
#         exclude = ["prodi", "user"]
        
# class KRSSerializer(serializers.ModelSerializer):
#     mahasiswa = MahasiswaSerializer(read_only=True)
#     class Meta:
#         model = KRS
#         fields = '__all__'
        

# class AnggotaKelasSerializer(serializers.ModelSerializer):
#     krs = KRSSerializer(read_only=True)
#     class Meta:
#         model = DetailKRS
#         # fields = "__all__"
#         exclude=["kelas"]

class MahasiswaCustomSerilaizer(serializers.ModelSerializer):
    
    class Meta:
        model=Mahasiswa
        # fields = "__all__"
        exclude=["prodi", "user"]

class PenilaianTambahanListSerializer(serializers.ModelSerializer):
    mahasiswa = MahasiswaCustomSerilaizer(read_only=True)
    
    class Meta:
        model=PenilaianTambahan
        fields="__all__"
        
class PenilaianTambahanCreateSerializer(serializers.Serializer):
    pertemuan_id=serializers.IntegerField()
    mahasiswa_id=serializers.IntegerField()
    point=serializers.IntegerField()
    keterangan=serializers.CharField()
    # class Meta:
    #     model = PenilaianTambahan
    #     fields = "__all__"