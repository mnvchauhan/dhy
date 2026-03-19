from rest_framework import generics
from .models import Movie, Show
from .serializers import MovieSerializer, ShowSerializer

# Yeh API saari movies ki list degi
class MovieListView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

# Yeh API saare chalne wale shows ki list degi
class ShowListView(generics.ListAPIView):
    queryset = Show.objects.all()
    serializer_class = ShowSerializer


from django.db import transaction
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Seat, Show, Booking, BookedSeat
from django.contrib.auth.models import User

# Yeh API Seat Book karne ke kaam aayegi
class BookTicketAPIView(APIView):
    def post(self, request):
        show_id = request.data.get('show_id')
        seat_id = request.data.get('seat_id')

        try:
            # 1. ATOMIC TRANSACTION: Agar beech me code fata, toh poora process reverse (rollback) ho jayega.
            with transaction.atomic():
                
                # 2. THE MASTERSTROKE (SQL LOCKING): 
                # select_for_update() database row ko lock kar dega. Jab tak yeh user ki booking 
                # complete nahi hoti, koi doosra user is seat ko read/write nahi kar payega.
                seat = Seat.objects.select_for_update().get(id=seat_id)
                show = Show.objects.get(id=show_id)

                # 3. Check karte hain ki kya yeh seat is show ke liye pehle se book toh nahi hai?
                is_booked = BookedSeat.objects.filter(seat=seat, booking__show=show).exists()

                if is_booked:
                    # Agar doosra user 1 millisecond late aaya, toh use yeh error mil jayega.
                    return Response(
                        {"error": "Too late! Seat already booked."}, 
                        status=status.HTTP_400_BAD_REQUEST
                    )

                # 4. Agar khali hai, toh Booking create karo
                # (Abhi testing ke liye hum database ke pehle user ko dummy user maan rahe hain)
                dummy_user = User.objects.first() 

                booking = Booking.objects.create(
                    user=dummy_user,
                    show=show,
                    total_amount=show.base_price,
                    status='Confirmed'
                )

                # 5. Seat ko booking se link kar do
                BookedSeat.objects.create(
                    booking=booking,
                    seat=seat,
                    price_paid=show.base_price
                )

            # Transaction successful! Lock khul jayega.
            return Response({"message": "Success! Seat Locked & Ticket Booked. 🎟️"}, status=status.HTTP_201_CREATED)

        except Seat.DoesNotExist:
            return Response({"error": "Invalid Seat ID"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)