from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User



class Products(models.Model):
    CATEGORY_CHOICES = [
        ('tv', 'TV'),
        ('mobile', 'Mobile'),
        ('laptop', 'Laptop'),
        ('camera', 'Camera'),
        ('ac', 'Air Conditioner'),
        ('fridge', 'Refrigerator'),
        ('washing_machine', 'Washing Machine'),
        ('clothing', 'Clothing'),
        ('shoes', 'Shoes'),
        ('furniture', 'Furniture'),
    ]
    product_name = models.CharField(max_length=100)
    product_price = models.DecimalField(max_digits=10, decimal_places=2)
    product_description = models.TextField()
    category=models.CharField(max_length=50,choices=CATEGORY_CHOICES)
    product_image = models.ImageField(upload_to='products/')
    product_stock = models.IntegerField()

    def __str__(self):
        return self.product_name

    


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.product.product_name} ({self.user.username})"

class Favourite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Products, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.product.product_name} ({self.user.username})"
    
class Orders(models.Model):
    STATUS_CHOICES = [
        ('processing', 'Order Processing'),
        ('shipping', 'Shipping'),
        ('out_for_delivery', 'Out for Delivery'),
        ('delivered', 'Delivered'),
        ('cancel','Cancelled'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1) 
    created_at = models.DateTimeField(default=timezone.now)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='processing'
    )

    def __str__(self):
        return f"{self.product.product_name} ({self.user.username})"
    
from django.db import models
from django.contrib.auth.models import User
from .models import Products  # import your Products model

class Payment(models.Model):
    PAYMENT_METHODS = [
        ('card', 'Credit/Debit Card'),
        ('upi', 'UPI'),
        ('cod', 'Cash on Delivery'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    address = models.CharField(max_length=200, default=1,null=False)

    payment_method = models.CharField(max_length=50, choices=PAYMENT_METHODS)

    # Optional fields depending on method
    cc_number = models.CharField(max_length=50, blank=True, null=True, default=None)
    cc_expiry = models.CharField(max_length=50, blank=True, null=True, default=None)
    cc_cvv = models.CharField(max_length=20, blank=True, null=True, default=None)
    upi_id = models.CharField(max_length=100, blank=True, null=True, default=None)

    def __str__(self):
        return f"{self.product.product_name} ({self.user.username}) - {self.payment_method}"


class Turnover(models.Model):
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    date = models.DateTimeField(auto_now_add=True)
