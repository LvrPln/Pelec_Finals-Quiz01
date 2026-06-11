from rest_framework import views, status
from rest_framework.response import Response
from .serializers import BookSerializer
from . import models
from django.shortcuts import get_object_or_404

class BookListView(views.APIView):

    def get(self, request):
        queryset = models.Book.objects.all()
        serializer = BookSerializer(queryset, many=True)

        return Response({
            "data": serializer.data,
            "lenght": len(serializer.data)
        }, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data
        serializer = BookSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response("Book added!", status=status.HTTP_201_CREATED)


class BookDetailView(views.APIView):

    def get(self, request, pk):
        data = get_object_or_404(models.Book, pk=pk)
        serializer = BookSerializer(data)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, pk):
        data = get_object_or_404(models.Book, pk=pk)
        data.delete()

        return Response("Book Deleted!", status=status.HTTP_200_OK)