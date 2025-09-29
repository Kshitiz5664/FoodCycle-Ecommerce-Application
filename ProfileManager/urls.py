from django.urls import path
from .views import ProfileDetailView,ProfileUpdateView,AddressCreateView

urlpatterns = [
    path("profile/", ProfileDetailView.as_view(), name="profile_detail"),
    path("profile_Update/", ProfileUpdateView.as_view(), name="profile_Update"),
    path("profile/address/add/", AddressCreateView.as_view(), name="address_create"),
    
]
