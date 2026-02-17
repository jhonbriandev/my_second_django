from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
    
class Supplier(models.Model):
    name = models.CharField(max_length=150)
    ruc= models.CharField(max_length=11)
    phone = models.CharField(max_length=15)
    address= models.CharField(max_length=150)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)

    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null= True)

    price_purchase = models.DecimalField(max_digits=10, decimal_places=2)
    price_sales = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    expired_data = models.DateField()
    batch = models.CharField(max_length=50)
    active= models.BooleanField(default=True)

    def __str__(self):
        return self.name