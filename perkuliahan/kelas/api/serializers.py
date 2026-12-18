from rest_framework import serializers
from academic.models import DetailKRS, Mahasiswa, KRS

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