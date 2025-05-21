from django.urls import path
from . import views

urlpatterns = [
    path('', views.hello, name='hello'),
    path('airports', views.airports, name='airports'),
    path('search', views.search, name='search'),
    path('book', views.book, name='book'),
    path('searchform', views.search_form, name='searchform'),
]