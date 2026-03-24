from rest_framework import generics, status
from rest_framework.response import Response
from .models import Hotel, Reservation
from .serializers import HotelSerializer, ReservationSerializer

from rest_framework.views import APIView
import json
import os
from django.conf import settings

class HotelListView(APIView):
    def get(self, request, *args, **kwargs):
        json_file_path = os.path.join(settings.BASE_DIR, 'hotels_data.json')
        with open(json_file_path, 'r') as file:
            hotels_data = json.load(file)
        return Response(hotels_data, status=status.HTTP_200_OK)

class ReservationCreateView(generics.CreateAPIView):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            reservation = serializer.save()
            return Response(
                {"confirmation_number": reservation.confirmation_number},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
