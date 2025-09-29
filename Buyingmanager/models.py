from django.db import models
from django.conf import settings
from ProductManager.models import FoodProduct
from ProfileManager.models import Address

class Order(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("accepted", "Accepted"),
        ("in_transit", "In Transit"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]

    buyer = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        related_name="buyer_orders"
    )
    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        related_name="seller_orders"
    )
    product = models.ForeignKey(
        FoodProduct, 
        on_delete=models.CASCADE,
        related_name="orders"
    )
    pickup_address = models.ForeignKey(
        Address, 
        on_delete=models.CASCADE,
        related_name="pickup_orders"
    )
    drop_address = models.ForeignKey(
        Address, 
        on_delete=models.CASCADE,
        related_name="drop_orders"
    )
    delivery_man = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.SET_NULL,
        related_name="delivery_orders",
        null=True, blank=True
    )
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES,
        default="pending"
    )

    def __str__(self):
        return f"Order #{self.id} - {self.product.name} by {self.buyer}"
