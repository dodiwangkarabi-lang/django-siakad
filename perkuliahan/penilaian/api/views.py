from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .. import services
from .. import dto
from . import serializers

# autentikasi dan otorisasi
from rest_framework.permissions import IsAuthenticated
from accounts.auth.permission import (
    IsDosen, IsMahasiswa, IsTU
)

class NilaiAkhirSayaAPIView(APIView):
    permission_classes = [IsAuthenticated, IsMahasiswa]
    
    def get(self, request, kelas_id: int):
        user = request.user
        svc = services.NilaiAkhirService()
        hasil = svc.get_nilai_akhir_by_user(user=user, kelas_id=kelas_id)
        if hasil.is_success:
            ser = serializers.NilaiAkhirMahasiswaSerializer(instance=hasil.data, many=False)
            return Response(ser.data, status=status.HTTP_200_OK)
        return Response(hasil.errors, status=status.HTTP_400_BAD_REQUEST)

class NilaiAkhirAPIView(APIView):
    permission_classes = [IsAuthenticated, IsDosen]
    
    def get(self, request, kelas_id: int):
        svc = services.NilaiAkhirService()
        hasil = svc.get_nilai_akhir(kelas_id=kelas_id)
        if hasil.is_success:
            ser = serializers.NilaiAkhirMahasiswaSerializer(instance=hasil.data, many=True)
            return Response(ser.data, status=status.HTTP_200_OK)
        return Response(hasil.errors, status=status.HTTP_400_BAD_REQUEST)

class TotalPointTambahanAPIView(APIView):
    permission_classes = [IsAuthenticated, IsMahasiswa]
    
    def get(self, request, kelas_id:int):
        user = request.user
        mahasiswa = user.mahasiswa
        # print(mahasiswa)
        svc = services.PenilaianTambahanService()
        hasil = svc.total_nilai_tambahan(mahasiswa_id=mahasiswa.id, kelas_id=kelas_id)
        if hasil.is_success:
            return Response(hasil.data, status=status.HTTP_200_OK)
        return Response(hasil.errors, status=status.HTTP_400_BAD_REQUEST)

class TotalPointTambahanMasiswaAPIView(APIView):
    permission_classes = [IsAuthenticated, IsDosen]
    
    def get(self, request, kelas_id:int, mahasiswa_id: int):
        svc = services.PenilaianTambahanService()
        hasil = svc.total_nilai_tambahan(mahasiswa_id=mahasiswa_id, kelas_id=kelas_id)
        if hasil.is_success:
            return Response(hasil.data, status=status.HTTP_200_OK)
        return Response(hasil.errors, status=status.HTTP_400_BAD_REQUEST)

class PenilaianTambahanListAPIView(APIView):
    def get(self, request, kelas_id:int):
        svc = services.PenilaianTambahanService()
        hasil = svc.penilaian_tambahan_list(kelas_id=kelas_id)
        if hasil.is_success:
            ser = serializers.PenilaianTambahanListSerializer(instance=hasil.data, many=True)
            return Response(ser.data, status=status.HTTP_200_OK)
        return Response(hasil.errors, status=status.HTTP_400_BAD_REQUEST)

class PenilaianTambahanDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated, IsDosen]
    
    def post(self, request, penilaian_tambahan_id:int):
        svc = services.PenilaianTambahanService()
        hasil = svc.delete_penilaian_tambahan(penilaian_tambahan_id=penilaian_tambahan_id)
        if not hasil.is_success:
            return Response(hasil.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(hasil.messages, status=status.HTTP_204_NO_CONTENT)

class PenilaianTambahanCreateAPIView(APIView):
    permission_classes = [IsAuthenticated, IsDosen]
    
    def post(self, request):
        # print("request", request.data)
        ser = serializers.PenilaianTambahanCreateSerializer(data=request.data)
        
        if ser.is_valid():
            validated_data = ser.validated_data
            # print("validated_data", validated_data)
            svc = services.PenilaianTambahanService()
            data = dto.PenilaianTambahanCreateDTO(
                mahasiswa_id=validated_data.get("mahasiswa_id"),
                pertemuan_id=validated_data.get("pertemuan_id"),
                point=validated_data.get("point"),
                keterangan=validated_data.get("keterangan", "")
            )
            # print("data dto", data)
            result = svc.create_penilaian_tambahan(data=data)
            if not result.is_success:
                return Response(result.errors, status=status.HTTP_400_BAD_REQUEST)
            
            return Response(data={"messages": "berhasil dikirim"}, status=status.HTTP_201_CREATED)
        else:
            return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)