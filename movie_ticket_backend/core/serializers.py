from rest_framework import serializers
from .models import Movie, Show

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__' # Isse title, description, sab kuch API mein aayega

class ShowSerializer(serializers.ModelSerializer):
    # Nested Serializer: Taki show ke andar movie ki poori detail bhi aaye, sirf ID nahi
    movie = MovieSerializer(read_only=True) 
    
    class Meta:
        model = Show
        fields = '__all__'