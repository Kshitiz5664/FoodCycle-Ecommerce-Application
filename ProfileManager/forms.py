from django import forms
from .models import Profile, Address

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['name','mobile','dob','gender','profile_picture','bio']
        
class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ['address_type','address_line','pin','city','state','country','latitude','longitude']
        widgets = {
            "latitude": forms.HiddenInput(),
            "longitude": forms.HiddenInput(),
        }

        