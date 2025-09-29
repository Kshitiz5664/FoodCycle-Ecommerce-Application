from django.db import models
from datetime import date, timedelta
from django.conf import settings

# Create your models here.

class FoodProduct(models.Model):
    seller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="food_products")
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=[
        ("dairy", "Dairy"),
        ("bakery", "Bakery"),
        ("fruits", "Fruits"),
        ("vegetables", "Vegetables"),
        ("packaged", "Packaged"),
        ("other", "Other"),
    ])
    description = models.TextField(blank=True, null=True)
    highlight = models.CharField(max_length=150, blank=True, null=True)  # short tagline
    price = models.DecimalField(max_digits=7, decimal_places=2)
    quantity = models.PositiveIntegerField()
    expiry_date = models.DateField()
    upload_date = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="purchased_foods")

    def is_expired(self):
        return date.today() > self.expiry_date

    def days_left(self):
        return (self.expiry_date - date.today()).days

    def __str__(self):
        return f"{self.name} ({self.seller})"



class DailyProductUpdate(models.Model):
    product = models.ForeignKey(FoodProduct, on_delete=models.CASCADE, related_name="updates")
    date = models.DateField(auto_now_add=True)
    Status = models.CharField(max_length=50, choices=[
        ("Fresh", "Fresh"),
        ("Slightly Fresh", "Slightly Fresh"),
        ("Slightly Damaged", "Slightly Damaged"),
        ("Damaged", "Damaged"),  
    ])
    description = models.TextField(blank=True, null=True)
    highlight = models.CharField(max_length=150, blank=True, null=True)

    def __str__(self):
        return f"Update for {self.product.name} on {self.date}"
    
class ProductImage(models.Model):

    product = models.ForeignKey(
        FoodProduct,
        on_delete=models.CASCADE,
        related_name="images"
    )
    update = models.ForeignKey(
        DailyProductUpdate,
        on_delete=models.CASCADE,
        related_name="images",
        null=True, blank=True
    )
    image = models.ImageField(upload_to="food_images/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.update:
            return f"Image for {self.product.name} update {self.update.date}"
        return f"General image for {self.product.name}"
