from django.shortcuts import render, redirect, get_object_or_404
from .models import Profile, Address
from .forms import ProfileForm, AddressForm
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.urls import reverse_lazy
from django.views.generic import  UpdateView, DetailView , CreateView
from decimal import Decimal, ROUND_DOWN

# Create your views here.

@method_decorator(login_required, name="dispatch")
class ProfileUpdateView(UpdateView):
    model = Profile
    form_class = ProfileForm
    template_name = "ProfileManager/UpdateProfile.html"
    success_url = reverse_lazy("profile_detail")

    def get_object(self):   
        profile, created = Profile.objects.get_or_create(user=self.request.user)
        print("DEBUG:", profile.name, profile.mobile, profile.dob, profile.gender)
        return profile 


@method_decorator(login_required, name="dispatch")
class ProfileDetailView(DetailView):
    model = Profile
    template_name = "ProfileManager/MyProfile.html"
    context_object_name = "profile"
    

    def get_object(self):

        return self.request.user.profile
    
@method_decorator(login_required, name="dispatch")
class AddressCreateView(CreateView):
    model = Address
    form_class = AddressForm
    template_name = "ProfileManager/AddressForm.html"
    success_url = reverse_lazy("profile_detail")

    def form_valid(self, form):
        form.instance.profile = self.request.user.profile
        if form.instance.latitude:
            form.instance.latitude = Decimal(form.instance.latitude).quantize(
                Decimal("0.000001"), rounding=ROUND_DOWN
            )
        if form.instance.longitude:
            form.instance.longitude = Decimal(form.instance.longitude).quantize(
                Decimal("0.000001"), rounding=ROUND_DOWN
            )
        return super().form_valid(form)