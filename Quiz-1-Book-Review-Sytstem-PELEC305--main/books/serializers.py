from rest_framework import serializers
from .models import Book



class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = "__all__"  

    def validate_title(self, value):
        if len(value) <= 5:
            raise serializers.ValidationError("Title cannot be less than 5.")
        return value

    def validate_rating(self, value):
        if value < 0 or value > 5:
            raise serializers.ValidationError("Invalid Rating.")
        return value
