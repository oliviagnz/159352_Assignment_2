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
        # Rotorua Shuttle Flights
        if day in (0,1,2,3,4):
            flight_time = timedelta(minutes=45)
            duration = (datetime.min + flight_time).time()
            d = time(0,45,0)
            # timestr="0000-01-01 00:45:00.0"
            seats = 4
            utcdate = date.astimezone(timezone.utc)
            flights += [
                ( #rotorua shuttle 1 morning (dairy flat -> rotorua)
                    scheduleid,
                    1,
                    'NZNE',
                    'NZRO',
                    (utcdate + timedelta(hours=6)),
                    (utcdate + timedelta(hours=6) + flight_time),
                    d,
                    seats,
                ),
                ( #rotorua shuttle 2 morning (rotorua -> dairy flat)
                    scheduleid + 1,
                    2,
                    'NZRO',
                    'NZNE',
                    (utcdate + timedelta(hours=8)),
                    (utcdate + timedelta(hours=8) + flight_time),
                    d,
                    seats,

                ),
                (  # rotorua shuttle 3 afternoon (dairy flat -> rotorua)
                    scheduleid + 2,
                    3,
                    'NZNE',
                    'NZRO',
                    (utcdate + timedelta(hours=16)),
                    (utcdate + timedelta(hours=16) + flight_time),
                    d,
                    seats,
                ),
                (  # rotorua shuttle 4 afternoon (rotorua -> dairy flat)
                    scheduleid + 3,
                    4,
                    'NZRO',
                    'NZNE',
                    (utcdate + timedelta(hours=18)),
                    (utcdate + timedelta(hours=18) + flight_time),
                    d,
                    seats,
                ),
            ]
            x = (date + timedelta(hours=18)).astimezone(timezone.utc).isoformat()
            print(x)
            print(type(x))
            scheduleid += 4
        # other if statements
        date += timedelta(days=1)
    for info in flights:
        print(info)
        # print(datetime.fromisoformat(info[2]))
        c = models.Schedule(*info)
        c.save()


def main():
    populate_airports()
    # populate_customers()
    populate_schedule()

if __name__ == '__main__':
    main()