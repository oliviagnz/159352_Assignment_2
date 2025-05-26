import random
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'assignment2.settings')
import django
django.setup()
from datetime import datetime, timedelta, timezone, time
import airportapp.models as models

def gobble_file(filename, mode='r'):
    with open(filename, mode) as fin:
        content = fin.read()
    return content

def populate_airports():
    airports = [
        ('NZNE', 'North Shore Dairy Flat Airport', 'Auckland North Shore'),
        ('NZRO', 'Rotorua Airport', 'Rotorua / Bay of Plenty'),
        ('NZCI', 'Tuuta Airport', 'Chatham Islands'),
        ('NZGB', 'Claris Airport', 'Great Barrier Island'),
        ('NZTL', 'Lake Tekapo Airport', 'Mackenzie District'),
        ('YMML', 'Melbourne Airport', 'Victoria, Australia')
    ]
    for info in airports:
        print(info)
        a = models.Airport(*info)
        a.save()

def populate_customers():
    people = gobble_file('randomnames.csv')
    customers = []
    for person in people.split('\n'):
        details = person.split(',')
        if details[0] != '':
            customers.append((int(details[0]), details[1], details[2], details[3], details[4], details[5]))
    for info in customers:
        print(info)
        c = models.Customer(*info)
        c.save()

def update_prices():
    # prices separate to allow easy updates for sales etc.
    flights = models.Schedule.objects.all()
    for flight in flights:
        if flight.flightNumber in (1,2,3,4):
            flight.price = 50
        elif flight.flightNumber in (5,7):
            flight.price = 74.99
        elif flight.flightNumber in (8,6):
            flight.price = 99.95
        elif flight.flightNumber in (9,10):
            flight.price = 125
        else:
            flight.price = 199.99
        flight.save()

def populate_schedule():
    # SCHEDULE (ALL TIMES LISTED IN LOCAL TIMEZONE):
    # WEEKDAY ROTORUA SHUFFLE: 6AM DAIRY FLAT TO ROTORUA, 8AM ROTORUA TO DAIRY FLAT, 4PM DAIRY FLAT TO ROTORUA, 6PM ROTORUA TO DAIRY FLAT
    # OTHER FLIGHTS:
    # MONDAY -  9AM DAIRY FLAT TO GREAT BARRIER ISLAND,  1PM DAIRY FLAT TO LAKE TEKAPO,
    # TUESDAY - 9AM GREAT BARRIER ISLAND TO DAIRY FLAT, 1PM TEKAPO TO DAIRY FLAT, 2PM DAIRY FLAT TO CHATHAM ISLANDS
    # WEDNESDAY - 9AM DAIRY FLAT TO GREAT BARRIER ISLAND, 1PM CHATHAM ISLANDS TO DAIRY FLAT
    # THURSDAY - 9AM GREAT BARRIER ISLAND TO DAIRY FLAT
    # FRIDAY - 9AM DAIRY FLAT TO GREAT BARRIER ISLAND, 10AM DAIRY FLAT TO MELBOURNE, 1PM DAIRY FLAT TO CHATHAM ISLANDS
    # SATURDAY - 9AM GREAT BARRIER ISLAND TO DAIRY FLAT, 1PM CHATHAM ISLANDS TO DAIRY FLAT
    # SUNDAY - 2PM MELBOURNE TO DAIRY FLAT


    # start date in local NZ time
    date = datetime(2025, 6, 1, 0, 0, 0, tzinfo=timezone(timedelta(hours=12)))
    # start date in utc
    calculation_range = timedelta(days=90)
    finaldate = date + calculation_range
    flights = []
    scheduleid = 0
    while date < finaldate:
        day = date.weekday()
        chatham_date = date.replace(tzinfo=timezone(timedelta(hours=12, minutes=45)))
        melbourne_date = date.replace(tzinfo=timezone(timedelta(hours=10)))
        # Rotorua Shuttle Flights
        if day in (0,1,2,3,4):
            flight_time = timedelta(minutes=45)
            d = time(0,45,0)
            seats = 4
            flights += [
                ( #rotorua shuttle 1 morning (dairy flat -> rotorua)
                    scheduleid,
                    1,
                    'NZNE',
                    'NZRO',
                    (date + timedelta(hours=6)),
                    (date + timedelta(hours=6) + flight_time),
                    d,
                    seats,
                ),
                ( #rotorua shuttle 2 morning (rotorua -> dairy flat)
                    scheduleid + 1,
                    2,
                    'NZRO',
                    'NZNE',
                    (date + timedelta(hours=8)),
                    (date + timedelta(hours=8) + flight_time),
                    d,
                    seats,

                ),
                (  # rotorua shuttle 3 afternoon (dairy flat -> rotorua)
                    scheduleid + 2,
                    3,
                    'NZNE',
                    'NZRO',
                    (date + timedelta(hours=16)),
                    (date + timedelta(hours=16) + flight_time),
                    d,
                    seats,
                ),
                (  # rotorua shuttle 4 afternoon (rotorua -> dairy flat)
                    scheduleid + 3,
                    4,
                    'NZRO',
                    'NZNE',
                    (date + timedelta(hours=18)),
                    (date + timedelta(hours=18) + flight_time),
                    d,
                    seats,
                ),
            ]
            scheduleid += 4
        # other flights
        if day == 0:
            flights += [
                ( # flight 5 dairy flat -> great barrier island
                    scheduleid,
                    5,
                    'NZNE',
                    'NZGB',
                    (date + timedelta(hours=9)),
                    (date + timedelta(hours=9) + timedelta(minutes=30)),
                    time(0,30,0),
                    4
                ),
                ( # flight 6 dairy flat -> lake tekapo
                    scheduleid + 1,
                    6,
                    'NZNE',
                    'NZTL',
                    (date + timedelta(hours=13)),
                    (date + timedelta(hours=13) + timedelta(hours=1, minutes=30)),
                    time(1,30,0),
                    5,
                ),
            ]
            scheduleid += 2
        elif day == 1:
            flights += [
                ( # flight 7 great barrier island -> dairy flat
                    scheduleid,
                    7,
                    'NZGB',
                    'NZNE',
                    (date + timedelta(hours=9)),
                    (date + timedelta(hours=9) + timedelta(minutes=30)),
                    time(0, 30, 0),
                    4
                ),
                ( # flight 8 lake tekapo -> dairy flat
                    scheduleid + 1,
                    8,
                    'NZTL',
                    'NZNE',
                    (date + timedelta(hours=13)),
                    (date + timedelta(hours=13) + timedelta(hours = 1, minutes=30)),
                    time(1,30,0),
                    5
                ),
                ( # flight 9 dairy flat -> chatham islands
                    scheduleid + 2,
                    9,
                    'NZNE',
                    'NZCI',
                    (date + timedelta(hours=14)),
                    (date + timedelta(hours = 2)).astimezone(timezone(timedelta(hours = 12, minutes = 45))),
                    time(2,0,0),
                    5
                )
            ]
            scheduleid += 3
        elif day == 2:
            flights += [
                ( # flight 5 dairy flat -> great barrier island
                    scheduleid,
                    5,
                    'NZNE',
                    'NZGB',
                    (date + timedelta(hours=9)),
                    (date + timedelta(hours=9) + timedelta(minutes=30)),
                    time(0, 30, 0),
                    4
                ),
                ( # flight 10 chatham islands -> dairy flat
                    scheduleid + 1,
                    10,
                    'NZCI',
                    'NZNE',
                    (chatham_date + timedelta(hours = 13)),
                    (chatham_date + timedelta(hours = 13) + timedelta(hours = 2)).astimezone(timezone(timedelta(hours = 12))),
                    time(2,0,0),
                    5
                )
            ]
            scheduleid += 2
        elif day == 3:
            flights += [
                ( # flight 7 great barrier island -> dairy flat
                    scheduleid,
                    7,
                    'NZGB',
                    'NZNE',
                    (date + timedelta(hours=9)),
                    (date + timedelta(hours=9) + timedelta(minutes=30)),
                    time(0, 30, 0),
                    4
                ),
            ]
            scheduleid += 1
        elif day == 4:
            flights += [
                (  # flight 5 dairy flat -> great barrier island
                    scheduleid,
                    5,
                    'NZNE',
                    'NZGB',
                    (date + timedelta(hours=9)),
                    (date + timedelta(hours=9) + timedelta(minutes=30)),
                    time(0, 30, 0),
                    4
                ),
                ( # flight 11 dairy flat -> melbourne
                    scheduleid + 1,
                    11,
                    'NZNE',
                    'YMML',
                    (date + timedelta(hours=10)),
                    (date + timedelta(hours=10) + timedelta(hours=3, minutes=30)).astimezone(timezone(timedelta(hours = 10))),
                    time(3, 30 ,0),
                    6
                ),
                (  # flight 9 dairy flat -> chatham islands
                    scheduleid + 2,
                    9,
                    'NZNE',
                    'NZCI',
                    (date + timedelta(hours=14)),
                    (date + timedelta(hours=2)).astimezone(timezone(timedelta(hours=12, minutes=45))),
                    time(2, 0, 0),
                    5
                )
            ]
            scheduleid += 3
        elif day == 5:
            flights += [
                (  # flight 7 great barrier island -> dairy flat
                    scheduleid,
                    7,
                    'NZGB',
                    'NZNE',
                    (date + timedelta(hours=9)),
                    (date + timedelta(hours=9) + timedelta(minutes=30)),
                    time(0, 30, 0),
                    4
                ),
                (  # flight 10 chatham islands -> dairy flat
                    scheduleid + 1,
                    10,
                    'NZCI',
                    'NZNE',
                    (chatham_date + timedelta(hours=13)),
                    (chatham_date + timedelta(hours=13) + timedelta(hours=2)).astimezone(timezone(timedelta(hours=12))),
                    time(2, 0, 0),
                    5
                )
            ]
            scheduleid += 2
        else:
            flights += [
                ( # flight 12 melbourne -> dairy flat
                    scheduleid,
                    11,
                    'YMML',
                    'NZNE',
                    (melbourne_date + timedelta(hours=14)),
                    (melbourne_date + timedelta(hours=14) + timedelta(hours=3, minutes=30)).astimezone(timezone(timedelta(hours = 12))),
                    time(3, 30, 0),
                    6
                )
            ]
            scheduleid += 1
        date += timedelta(days=1)
    for info in flights:
        print(info)
        c = models.Schedule(*info)
        c.save()


def main():
    # populate_airports()
    # populate_customers()
    # populate_schedule()
    update_prices()

if __name__ == '__main__':
    main()