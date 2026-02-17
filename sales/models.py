from django.db import models
from customer.models import Customer
from inventory.models import Product
from django.conf import settings

class Sales(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True,blank = True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    date = models.DateTimeField(auto_now=True)
    total = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = "sales_sale"

class DetailSales(models.Model):
    sales = models.ForeignKey(Sales, on_delete=models.CASCADE, related_name='details_sales')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)

    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits= 10, decimal_places=2)
    subtotal = models.DecimalField(max_digits= 10, decimal_places=2)

    class Meta:
        db_table = "sales_detailsale"