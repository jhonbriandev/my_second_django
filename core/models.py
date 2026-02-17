from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    roles = (('admin','Administrator'),
             ('pharmacist','Pharmacist'),
             ('cashier','Cashier'),)
    rol = models.CharField(max_length=20, choices= roles)
