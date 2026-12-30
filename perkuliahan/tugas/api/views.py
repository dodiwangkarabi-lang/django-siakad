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

class HapusTugasyangDikumpulApiView(APIView):
    permission_classes = [IsAuthenticated, IsDosen]
    
    def post(self, request, kumpul_tugas_id:int):
        svc = services.KumpulTugasService()
        hasil = svc.hapus_tugas_yang_dikumpul(kumpul_tugas_id=kumpul_tugas_id)
        if hasil.is_success:
            return Response(status=status.HTTP_200_OK)
        return Response(data=hasil.errors, status=status.HTTP_400_BAD_REQUEST)

class TugasDetailAPIView(APIView):
    permission_classes = [IsAuthenticated, IsDosen]
    
    def get(self, request, tugas_id: int):
        svc = services.TugasService()
        hasil = svc.detail_tugas(tugas_id=tugas_id)
        if not hasil.is_success:
            return Response(hasil.errors, status=status.HTTP_400_BAD_REQUEST)
        ser = serializers.TugasDetailSerializer(instance=hasil.data, many=False)
        return Response(ser.data, status=status.HTTP_200_OK)

class KirimTugasByDosenAPIView(APIView):
    permission_classes = [IsAuthenticated, IsDosen]
    
    def post(self, request, tugas_id):
        ser = serializers.KirimTugasByDosenSerialzer(data=request.data)
        
        if ser.is_valid():
            validated_data = ser.validated_data
            svc = services.TugasService()
            data = dto.KirimTugasDTO(
                mahasiswa_id=validated_data.get("mahasiswa_id"),
                url=validated_data.get("url", ""),
                keterangan=validated_data.get("keterangan", "")
            )
            result = svc.kirim_tugas(tugas_id=tugas_id, data=data)
            if not result.is_success:
                return Response(result.errors, status=status.HTTP_400_BAD_REQUEST)
            
            return Response(data={"messages": "berhasil dikirim"}, status=status.HTTP_201_CREATED)
        else:
            return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)