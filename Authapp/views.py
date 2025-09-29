from django.shortcuts import render,redirect
from .forms import RegisterForm
from django.views.generic.edit import CreateView
from django.contrib.auth.views import LoginView
from .models import CustomUser
from .forms import RegisterForm
from django.contrib.auth.models import Group
from django.urls import reverse_lazy
from django.contrib.auth import logout
from ProfileManager.models import Profile
from ProductManager.models import FoodProduct







# Create your views here.

def index(request):
    products = FoodProduct.objects.all()
    return render(request, "Authapp/index.html", {"products": products})


#class based Create view
class SignUpView(CreateView):
    model = CustomUser
    form_class = RegisterForm  
    template_name = "Authapp/RegistrationForm.html"
    
    def form_valid(self, form):
        user = form.save()

        # assign group from query param (?role=User / ?role=Delivery Captain)
        role = self.request.GET.get("role", "User")  # Default User

        # Add user to group
        group, _ = Group.objects.get_or_create(name=role)
        user.groups.add(group)

        # Create profile with role
        profile, created = Profile.objects.get_or_create(user=user)
        profile.role = role
        profile.save()

        return redirect("Login")


# Login View
class loginView(LoginView):
    template_name = "Authapp/loginForm.html"
    
    def get_success_url(self):
        user = self.request.user
        if user.is_superuser or user.is_staff:
            return reverse_lazy("admin:index")
        elif user.groups.filter(name="DeliveryCaptian").exists():
            return reverse_lazy("captain_dashboard")
        else:
            return reverse_lazy("home")
        

# Greet View
def greetView(request):
    return render(request, "Authapp/greetPage.html")

def logout_view(request):
    logout(request)
    return redirect('Login')
