from django.urls import path
from . import views

urlpatterns = [
    path('', views.hello, name='hello'),
    path('airports', views.airports, name='airports'),
]