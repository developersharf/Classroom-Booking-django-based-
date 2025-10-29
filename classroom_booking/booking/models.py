from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta, datetime
from django.utils.timezone import localdate

class Room(models.Model):
    ROOM_CHOICES = [
        ('101', 'Room 101'),
        ('102', 'Room 102'),
        ('103', 'Room 103'),
        ('104', 'Room 104'),
        ('105', 'Room 105'),
        ('201', 'Room 201'),
        ('202', 'Room 202'),
        ('203', 'Room 203'),
        ('204', 'Room 204'),
        ('205', 'Room 205'),
        ('301', 'Room 301'),
        ('302', 'Room 302'),
        ('303', 'Room 303'),
        ('304', 'Room 304'),
        ('305', 'Room 305'),
        ('401', 'Room 401'),
        ('402', 'Room 402'),
        ('403', 'Room 403'),
        ('404', 'Room 404'),
        ('405', 'Room 405'),
        ('501', 'Room 501'),
        ('502', 'Room 502'),
        ('503', 'Room 503'),
        ('504', 'Room 504'),
        ('505', 'Room 505'),
    ]

    name = models.CharField(max_length=3, choices=ROOM_CHOICES, unique=True)
    capacity = models.IntegerField()
    location = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    purpose = models.TextField()
    is_checked_out = models.BooleanField(default=False)

    class Meta:
        unique_together = ('room', 'date', 'start_time', 'end_time')

    def clean(self):
        today = localdate()
        max_date = today + timedelta(days=7)

        # 1. Date must be within next 7 days
        if not (today <= self.date <= max_date):
            raise ValidationError({'date': 'Date must be within the next 7 days (including today).'})

        # 2. Start time must be before end time
        if self.start_time >= self.end_time:
            raise ValidationError({'start_time': 'Start time must be earlier than end time.'})

        
        start_dt = datetime.combine(self.date, self.start_time)
        end_dt = datetime.combine(self.date, self.end_time)
        duration = end_dt - start_dt

        if duration < timedelta(minutes=40):
            raise ValidationError({'end_time': 'The booking must be at least 40 minutes long.'})

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)