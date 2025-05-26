from django.urls import path
from . import views
from .views import customer_bookings

urlpatterns = [
    path('', views.hello, name='hello'),
    path('airports', views.airports, name='airports'),
    path('search', views.search, name='search'),
    path('book', views.book, name='book'),
    path('searchform', views.search_form, name='searchform'),
    path('search_results', views.display_search_results, name='search_results'),
    path('booking_page', views.booking_page, name='booking_page'),
    path('num_bookings', views.num_bookings, name='num_bookings'),
    path('seats_available', views.seats_available, name='seats_available'),
    path('details_page', views.details_page, name='details_page'),
    path('customer_bookings', views.customer_bookings, name='customer_bookings'),
    path('flight_details', views.flight_details, name='flight_details'),
    path('delete_booking', views.delete_booking, name='delete_booking'),
    path('display_invoice', views.display_invoice, name='display_invoice'),
    path('get_airport_by_code', views.get_airport_by_code, name='get_airport_by_code'),
]