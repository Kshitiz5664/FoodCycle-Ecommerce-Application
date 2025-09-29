from django.db import models
from Authapp.models import CustomUser

# Create your models here.

class Profile(models.Model):
    GENDER_CHOICES = (
        ("M", "Male"),
        ("F", "Female"),
        ("O", "Other"),
    )
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="profile")
    name = models.CharField(max_length=150)
    mobile = models.CharField(max_length=10)
    dob = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    profile_picture = models.ImageField(upload_to="profiles/", blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    role = models.CharField(
        max_length=50,
        choices=[("User", "User"), ("DeliveryCaptian", "DeliveryCaptian")],
        default="User",
        editable=False 
    )
    
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    @property
    def email(self):
        return self.user.email
    
    @property
    def group_name(self):
        role = self.user.groups.first()
        return role.name if role else "No Group"
    
    def __str__(self):
        return f"{self.user.email} Profile"


class Address(models.Model):
    ADDRESS_TYPES = (
        ("pickup", "Pickup"),
        ("delivery", "Delivery"),
    )
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="addresses")
    address_type = models.CharField(max_length=20, choices=ADDRESS_TYPES, default="delivery")
    address_line = models.TextField()
    pin = models.CharField(max_length=6)
    city = models.CharField(max_length=100,default="Indore")
    state = models.CharField(max_length=100,default="Madhya Pradesh")
    country = models.CharField(max_length=100, default="India")
    
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)

    is_default = models.BooleanField(default=False)
    def __str__(self):
        return f"{self.address_type.title()} - {self.city}"
    