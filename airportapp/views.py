from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

from airportapp.models import Airport, Booking


# Create your views here.
def hello(request):
    text = '<h1>Hello World!</h1>'
    return HttpResponse(text)


def airports(request):
    airport_data = {}
    for airport in Airport.objects.all():
        airport_data[airport.code] = airport.name, airport.region
    return JsonResponse(airport_data)

def book(request):
    booking = Booking(
        bookingID = request.POST['bookingID'],
        customerID = request.POST['customerID'],
        scheduleID = request.POST['scheduleID'],
    )

    booking.save()

    booking_id = request.POST['bookingID']
    customer_id = request.POST['customerID']
    schedule_id = request.POST['scheduleID']

    return JsonResponse(
        {
            'bookingID': booking_id, 'customerID': customer_id, 'scheduleID': schedule_id
        }
    )




