
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('villas/', views.villa_list, name='villa_list'),
    path('book/', views.book_villa, name='book_villa'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='user_login'),
    path('logout/', views.user_logout, name='user_logout'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('cancel-booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
    path('feedback/', views.feedback, name='feedback'),
    path('contact/', views.contact, name='contact'),
]
