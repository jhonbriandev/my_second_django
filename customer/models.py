from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=150)
    dni = models.CharField(max_length=8)
    phone = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return self.name
