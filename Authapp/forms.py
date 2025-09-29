from .models import CustomUser
from django import forms
from ProfileManager.models import Profile   

class RegisterForm(forms.ModelForm):

    name = forms.CharField(max_length=150,widget=forms.TextInput(attrs={'placeholder': 'Full Name'}))
    
    mobile = forms.CharField(max_length=10)
    
    dob = forms.DateField(required=False,widget=forms.DateInput(attrs={"type": "date"}))
    
    gender = forms.CharField(max_length=1)
    
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter password'})
    )
    
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm password'})
    )
    
    class Meta: 
        model = CustomUser
        fields = ['name','email','mobile','dob','gender','password','confirm_password']
        
    
    def clean(self):
        cleaned_data =  super().clean()
        password = cleaned_data.get("password") # get Passwrd
        confirm_password = cleaned_data.get("confirm_password") # get confirmPassword
        
        if password and confirm_password and password != confirm_password: #Check them
            self.add_error("confirm_password", "Passwords do not match.")

        return cleaned_data
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
            Profile.objects.get_or_create(   # 👈 ensures one profile only
                user=user,
                defaults={
                    "name": self.cleaned_data["name"],
                    "mobile": self.cleaned_data["mobile"],
                    "dob": self.cleaned_data["dob"],
                    "gender": self.cleaned_data["gender"],
                },
            )
        return user