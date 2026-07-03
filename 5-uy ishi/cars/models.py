from django.db import models
from django.contrib.auth.models import User


class CarBrand(models.Model):
    name = models.CharField(max_length=255, unique=True)
    country = models.TextField()

    def __str__(self):
        return self.name


class Cars(models.Model):
    model_name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    color = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    brand = models.ForeignKey(CarBrand, on_delete=models.CASCADE, related_name='car')

    def __str__(self):
        return self.model_name


class Comment(models.Model):
    text = models.TextField()
    car = models.ForeignKey(Cars, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text
