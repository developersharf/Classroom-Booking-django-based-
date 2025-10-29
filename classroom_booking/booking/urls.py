from django.urls import path
from . import views
from .views import BookingLoginView
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('check/', views.check_availability, name='check_availability'),
    path('book/', views.book_room, name='book_room'),
    path('checkout/<int:booking_id>/', views.checkout, name='checkout'),
    path('accounts/signup/', views.signup, name='signup'),
    path('accounts/login/', BookingLoginView.as_view(), name='login'),
    path('book/<int:room_id>/', views.book_room, name='book_room_with_id'),
    path('accounts/logout/', views.custom_logout, name='logout'),
    path('booking/edit/<int:booking_id>/', views.edit_booking, name='edit_booking'),
    path('booking/delete/<int:booking_id>/', views.delete_booking, name='delete_booking'),



]


