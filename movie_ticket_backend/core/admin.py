from django.contrib import admin
from .models import Movie, Theater, Screen, Show, Seat, Booking, BookedSeat

# In sabko admin panel me dikhane ke liye register kar rahe hain
admin.site.register(Movie)
admin.site.register(Theater)
admin.site.register(Screen)
admin.site.register(Show)
admin.site.register(Seat)
admin.site.register(Booking)
admin.site.register(BookedSeat)