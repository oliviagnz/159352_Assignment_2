from django.db import models

# Create your models here.
class Airport(models.Model):
    code = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=60)
    region = models.CharField(max_length=60)
    class Meta:
        db_table = 'Airport'

class Schedule(models.Model):
    scheduleID = models.IntegerField(primary_key=True)
    flightNumber = models.IntegerField()
    origin = models.ForeignKey('Airport', related_name='origin' ,on_delete=models.CASCADE)
    destination = models.ForeignKey('Airport', related_name='destination' ,on_delete=models.CASCADE)
    departureDate = models.DateTimeField(default='2000-01-01 00:00:00.0')
    arrivalDate = models.DateTimeField(default='2000-01-01 00:00:00.0')
    flightTime = models.TimeField(default='00:00:00.0')
    seats = models.IntegerField(default = 0)
    class Meta:
        db_table = 'Schedule'

class Customer(models.Model):
    customerID = models.IntegerField(primary_key=True)
    title = models.CharField(max_length=4)
    firstName = models.CharField(max_length=60)
    lastName = models.CharField(max_length=60)
    gender = models.CharField(max_length=1)
    email = models.EmailField(max_length=254)
    class Meta:
        db_table = 'Customer'

class Booking(models.Model):
    bookingID = models.IntegerField(primary_key=True)
    schedule = models.ForeignKey('Schedule', related_name='schedule', on_delete=models.CASCADE)
    customer = models.ForeignKey('Customer', related_name='customer', on_delete=models.CASCADE)
    class Meta:
        db_table = 'Booking'
