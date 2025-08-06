from django.shortcuts import render
from .serializers import MovieSerializer
from rest_framework import viewsets
from .models import MovieInfo
# Create your views here.


class MovieViewSet(viewsets.ModelViewSet):

    queryset = MovieInfo.objects.all()
    serializer_class = MovieSerializer


class ActionMoviesViewSet(viewsets.ModelViewSet):
    queryset = MovieInfo.objects.filter(type='Action')
    serializer_class = MovieSerializer


class ComedyMoviesViewSet(viewsets.ModelViewSet):
    queryset = MovieInfo.objects.filter(type='Comedy')
    serializer_class = MovieSerializer


class ThrillerMoviesViewSet(viewsets.ModelViewSet):
    queryset = MovieInfo.objects.filter(type='Thriller')
    serializer_class = MovieSerializer


class DramaMoviesViewSet(viewsets.ModelViewSet):
    queryset = MovieInfo.objects.filter(type='Drama')
    serializer_class = MovieSerializer
