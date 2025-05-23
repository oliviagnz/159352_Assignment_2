from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

from airportapp.models import Airport, Booking, Schedule


# Create your views here.
def hello(request):
    return render(request, 'index.html', {})

def search_form(request):
    return render(request, 'searchform.html', {})

def display_search_results(request):
    return render(request, 'searchresults.html', {})

@csrf_exempt
def search(request):
    start_date = request.GET.get('start_date')
    print("test")
    print(start_date)
    end_date = request.GET.get('end_date')
    origin = request.GET.get('origin')
    destination = request.GET.get('destination')
    flights = {}
    for flight in Schedule.objects.filter(departureDate__range=(start_date, end_date), origin=origin, destination=destination):
        flights[flight.scheduleID] = flight.origin.code, flight.destination.code,  flight.flightNumber, flight.departureDate, flight.arrivalDate, flight.flightTime, flight.seats
    return JsonResponse(flights)

def airports(request):
    airport_data = {}
    for airport in Airport.objects.all():
        airport_data[airport.code] = airport.name, airport.region
    return JsonResponse(airport_data)

def booking_page(request):
    return render(request, 'booking.html', {})

@csrf_exempt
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




