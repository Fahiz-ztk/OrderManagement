from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator


class User(AbstractUser):
    roles = [("ADMIN", "Admin"), ("CUSTOMER", "Customer")]
    role = models.CharField(max_length=20, choices=roles, default="CUSTOMER")
    def __str__(self):
        return self.username
    def save(self, *args, **kwargs):
        if self.is_superuser:
            self.role = "ADMIN"
        super().save(*args, **kwargs)

class Product(models.Model):
    name = models.CharField(max_length=30)
    price = models.DecimalField( max_digits=10, decimal_places=2, validators=[MinValueValidator(0)] )

    def __str__(self):
        return self.name


class Order(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    order_date = models.DateTimeField(auto_now_add=True)
    statuschoices = [
        ("PENDING", "Pending"),
        ("PROCESSING", "Processing"),
        ("COMPLETED", "Completed"),
        ("CANCELLED", "Cancelled"),
    ]
    status = models.CharField(max_length=20, choices=statuschoices, default="PENDING")


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField( max_digits=10, decimal_places=2, validators=[MinValueValidator(0)] )
