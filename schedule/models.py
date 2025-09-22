from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=100)
    def __str__(self):
        return self.user.username

class Schedule(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    SUNDAY = 'sun'
    MONDAY = 'mon'
    TUESDAY = 'tue'
    WEDNESDAY = 'wed'
    THURSDAY = 'thu'
    SATURDAY = 'sat'

    WEEKDAYS = [
    (SATURDAY,'شنبه'),
    (SUNDAY,'یکشنبه'),
    (MONDAY,'دوشنبه'),
    (TUESDAY,'سه شنبه'),
    (WEDNESDAY,'چهارشنبه'),
    (THURSDAY,'پنجشنبه')
    ]
    weekday = models.CharField(choices=WEEKDAYS, max_length=10, default=SATURDAY)
    subject = models.CharField(max_length=35)
    start_time = models.TimeField()
    end_time = models.TimeField()
    teachers_name = models.CharField(max_length=35, blank=True)
    gonna_happen = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username
