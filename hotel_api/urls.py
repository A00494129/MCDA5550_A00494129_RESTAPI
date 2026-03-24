from django.urls import path
from .views import HotelListView, ReservationCreateView

urlpatterns = [
    path('getListOfHotels/', HotelListView.as_view(), name='get_hotels'),
    path('reservationConfirmation/', ReservationCreateView.as_view(), name='reservation_confirm'),
]
