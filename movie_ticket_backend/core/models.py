from django.db import models
from django.contrib.auth.models import User

# 1. Movie Table
class Movie(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    duration_minutes = models.IntegerField()
    release_date = models.DateField()
    language = models.CharField(max_length=50)

    def __str__(self):
        return self.title

# 2. Theater (Cinema Hall) Table
class Theater(models.Model):
    name = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    address = models.TextField()

    def __str__(self):
        return f"{self.name} - {self.city}"

# 3. Screen (Theater ke andar multiple screens hoti hain)
class Screen(models.Model):
    theater = models.ForeignKey(Theater, on_delete=models.CASCADE, related_name='screens')
    name = models.CharField(max_length=50) # Example: Screen 1, Audi 2
    total_seats = models.IntegerField()

    def __str__(self):
        return f"{self.theater.name} - {self.name}"

# 4. Show (Kaunsi movie, kis screen par, kitne baje chalegi)
class Show(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    screen = models.ForeignKey(Screen, on_delete=models.CASCADE)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    base_price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.movie.title} at {self.screen} ({self.start_time.strftime('%d %b %H:%M')})"

# 5. Seat (Har screen ki fix seats hoti hain: A1, A2, etc.)
class Seat(models.Model):
    SEAT_TYPES = [('Standard', 'Standard'), ('Premium', 'Premium'), ('VIP', 'VIP')]
    
    screen = models.ForeignKey(Screen, on_delete=models.CASCADE, related_name='seats')
    row = models.CharField(max_length=5) # 'A', 'B', 'C'
    number = models.IntegerField()       # 1, 2, 3
    seat_type = models.CharField(max_length=20, choices=SEAT_TYPES, default='Standard')

    class Meta:
        unique_together = ('screen', 'row', 'number') # Ek screen par A1 do baar nahi ho sakti

    def __str__(self):
        return f"{self.row}{self.number} ({self.seat_type})"

# 6. Booking (User ka order)
class Booking(models.Model):
    STATUS_CHOICES = [('Pending', 'Pending'), ('Confirmed', 'Confirmed'), ('Cancelled', 'Cancelled')]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    show = models.ForeignKey(Show, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

# 7. BookedSeat (Kon si specific seat book hui)
class BookedSeat(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='booked_seats')
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE)
    price_paid = models.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        unique_together = ('booking', 'seat')