from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('airportapp.urls')),
    path('admin/', admin.site.urls),
    path('airportapp/', include('airportapp.urls')),
]