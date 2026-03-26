from django.db import models

# Create your models here.

class Category(models.Model):
    cat_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200, blank=False)
    description = models.TextField()

    date_added = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length = 200, blank=False)
    description = models.TextField()
    supplier = models.CharField(max_length=200, blank=False)
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=False)
    quantity_stock = models.IntegerField(max_digits=4, blank=False)

    date_added = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)

class Stock(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity_available = models.IntegerField(max_digits=4, blank=False)
