from django.db import models


class product(models.Model):
    price = models.DecimalField(max_digits=9, decimal_places=3)
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="products/")
    stock = models.IntegerField(default=0)


class Buy(models.Model):
    name = models.CharField(max_length=50)
    mobile = models.IntegerField()
    addrse = models.TextField()
    name_product = models.CharField(max_length=100, default="Unnamed Product")
    price_product = models.DecimalField(max_digits=9, decimal_places=3, default=0.000)


# Create your models here.
