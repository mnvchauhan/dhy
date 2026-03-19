from django.urls import path
from .views import MovieListView, ShowListView, BookTicketAPIView # Naya view import kiya

urlpatterns = [
    path('movies/', MovieListView.as_view(), name='movie-list'),
    path('shows/', ShowListView.as_view(), name='show-list'),
    
    # Nayi Booking API ka path
    path('book-ticket/', BookTicketAPIView.as_view(), name='book-ticket'),
]