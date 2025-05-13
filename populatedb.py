import random
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'assignment2.settings')
import django
django.setup()
from datetime import datetime, timedelta, timezone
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


def main():
    populate_airports()
    populate_customers()

if __name__ == '__main__':
    main()