from django.db import models


class MovieInfo(models.Model):
    MOVIE_TYPES = [
        ('Action', 'Action'),
        ('Comedy', 'Comedy'),
        ('Thriller', 'Thriller'),
        ('Drama', 'Drama'),
    ]

    name = models.CharField(max_length=300)
    duration = models.FloatField()
    rating = models.FloatField()
    release_time = models.DateTimeField()
    type = models.CharField(
        max_length=100, choices=MOVIE_TYPES, default='Action')  # new field
    image = models.ImageField(
        upload_to='images/', default='images/movie/movieimg.jpg')

    def __str__(self):
        return self.name
