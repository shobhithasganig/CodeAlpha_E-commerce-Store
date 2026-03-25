from django.db import models

class Product(models.Model):

    CATEGORY_CHOICES = [
        ('Electronics','Electronics'),
        ('Clothing','Clothing'),
        ('Footwear','Footwear'),
        ('Accessories','Accessories'),
        ('Home Decor','Home Decor'),
    ]

    name = models.CharField(max_length=200)

    price = models.FloatField()

    description = models.TextField()

    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)

    image = models.ImageField(upload_to='products/', null=True, blank=True)

    def __str__(self):
        return self.name
    

from django.contrib.auth.models import User


class Order(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    date = models.DateTimeField(auto_now_add=True)

    total_price = models.FloatField()

    def __str__(self):
        return str(self.id)


class OrderItem(models.Model):

    order = models.ForeignKey(Order, on_delete=models.CASCADE)

    product_name = models.CharField(max_length=200)

    price = models.FloatField()

    quantity = models.IntegerField()

    def __str__(self):
        return self.product_name