from rest_framework.routers import  SimpleRouter
from .views import (CountryViewSet, UserProfileViewSet, CityViewSet, ServiceViewSet,
                    HotelListAPIView, HotelDetailAPIView, HotelImageViewSet, RoomListAPIView, RoomDetailAPIView,
                    RoomImageViewSet, HotelCreateAPIView, HotelEditAPIView,
                    BookingViewSet, ReviewViewSet, FavoriteViewSet, FavoriteItemViewSet,
                    RegisterView, CustomLoginView, LogoutView)
from django.urls import path, include



router = SimpleRouter()
router.register(r'countries', CountryViewSet)
router.register(r'users', UserProfileViewSet)
router.register(r'cities', CityViewSet)
router.register(r'services', ServiceViewSet)
router.register(r'hotel-images', HotelImageViewSet)
router.register(r'room-images', RoomImageViewSet)
router.register(r'bookings', BookingViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'favorites', FavoriteViewSet)
router.register(r'favorite-items', FavoriteItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('hotels/', HotelListAPIView.as_view(), name='hotel_list'),
    path('hotels/<int:pk>/', HotelDetailAPIView.as_view(), name='hotel_detail'),
    path('rooms/', RoomListAPIView.as_view(), name='room_list'),
    path('rooms/<int:pk>/', RoomDetailAPIView.as_view(), name='room_detail'),
    path('hotels/create/', HotelCreateAPIView.as_view(), name='hotel_create'),
    path('hotels/create/<int:pk>/', HotelEditAPIView.as_view(), name='hotel_edit')
]

