import json

from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

from airportapp.models import Airport, Booking, Schedule, Customer


# Create your views here.
def hello(request):
    return render(request, 'index.html', {})

def search_form(request):
    return render(request, 'searchform.html', {})

def display_search_results(request):
    return render(request, 'searchresults.html', {})

def display_invoice(request):
    return render(request, 'invoice.html', {})

@csrf_exempt
def search(request):
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    origin = request.GET.get('origin')
    destination = request.GET.get('destination')
    flights = {}
    for flight in Schedule.objects.filter(departureDate__range=(start_date, end_date), origin=origin, destination=destination):
        flights[flight.scheduleID] = flight.origin.code, flight.destination.code,  flight.flightNumber, flight.departureDate, flight.arrivalDate, flight.flightTime, flight.seats, flight.price
    return JsonResponse(flights)

@csrf_exempt
def get_airport_by_code(request):
    code = json.loads(request.body)['code']
    code = code.upper().strip()
    airport = Airport.objects.get(code=code)
    return JsonResponse({airport.code: (airport.code, airport.name, airport.region)})

def airports(request):
    airport_data = {}
    for airport in Airport.objects.all():
        airport_data[airport.code] = airport.name, airport.region
    return JsonResponse(airport_data)

def booking_page(request):
    return render(request, 'booking.html', {})

def details_page(request):
    return render(request, 'details.html', {})

def num_bookings(request):
    max_id = 0
    for booking in Booking.objects.all():
        if booking.bookingID > max_id:
            max_id = booking.bookingID
    return JsonResponse({'id': (max_id + 1)})

def get_schedule_by_id(sched_id):
    result = 0
    for schedule in Schedule.objects.filter(scheduleID=sched_id):
        result = schedule
    return result

def get_customer_by_id(customer_id):
    result = 0
    for customer in Customer.objects.filter(customerID=customer_id):
        result = customer
    return result

@csrf_exempt
def customer_bookings(request):
    customer_id = json.loads(request.body)['customerID']
    bookings = {}
    for booking in Booking.objects.filter(customer_id=customer_id):
        bookings[booking.bookingID] = booking.bookingID, booking.schedule_id, booking.customer_id
    return JsonResponse(bookings)

@csrf_exempt
def flight_details(request):
    schedule_id = json.loads(request.body)['scheduleID']
    schedule = {}
    for flight in Schedule.objects.filter(scheduleID=schedule_id):
        schedule[flight.scheduleID] =  flight.scheduleID, flight.origin.code, flight.destination.code, flight.flightNumber, flight.departureDate, flight.arrivalDate, flight.flightTime, flight.seats, flight.price
    return JsonResponse(schedule)

@csrf_exempt
def seats_available(request):
    schedule_id = json.loads(request.body)['scheduleID']
    booked = 0
    schedule = 0
    for booking in Booking.objects.filter(schedule_id=schedule_id):
        booked += 1
    for flight in Schedule.objects.filter(scheduleID=schedule_id):
        schedule = flight
    return JsonResponse({'available': (schedule.seats - booked)})

@csrf_exempt
def book(request):
    data = json.loads(request.body)
    booking = Booking(
        bookingID = data['bookingID'],
        customer = get_customer_by_id(data['customerID']),
        schedule = get_schedule_by_id(data['scheduleID']),
    )
    booking.save()

    booking_id = data['bookingID']
    customer_id = data['customerID']
    schedule_id = data['scheduleID']

    return JsonResponse(
        {
            'bookingID': booking_id, 'customerID': customer_id, 'scheduleID': schedule_id
        }
    )

@csrf_exempt
def delete_booking(request):
    booking_id = json.loads(request.body)['bookingID']
    booking = Booking.objects.get(bookingID=booking_id)
    booking.delete()
    return JsonResponse({})




