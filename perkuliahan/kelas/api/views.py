from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .. import services
from .serializers import (
    AnggotaKelasSerializer
)

# autentikasi dan otorisasi
from rest_framework.permissions import IsAuthenticated
from accounts.auth.permission import (
    IsDosen, IsMahasiswa, IsTU
)

class AnggotaKelasApiView(APIView):
    permission_classes = [IsAuthenticated, IsDosen]
    
    def get(self, request, kelas_id):
        svc = services.KelasService()
        result = svc.anggota_kelas(kelas_id=kelas_id)

        if result.is_success:
            serializer = AnggotaKelasSerializer(result.data, many=True)
            return Response(data=serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(data={"error": "Gagal mengambil anggota kelas"}, status=status.HTTP_400_BAD_REQUEST)