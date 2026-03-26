from rest_framework import generics
from .models import Films
from .serializers import FilmsSerializer

class FilmsListAPIView(generics.ListCreateAPIView):
    queryset = Films.objects.all()
    serializer_class = FilmsSerializer

class FilmsCreateApiView(generics.CreateAPIView):
    queryset = Films.objects.all()
    serializer_class = FilmsSerializer

class FilmsDetailApiView(generics.RetrieveAPIView):
    queryset = Films.objects.all()
    serializer_class = FilmsSerializer

class FilmsEditApiView(generics.UpdateAPIView):
    queryset = Films.objects.all()
    serializer_class = FilmsSerializer

class FilmsDeleteApiView(generics.DestroyAPIView):
    queryset = Films.objects.all()
    serializer_class = FilmsSerializer