from django.shortcuts import render
from django.views.generic import TemplateView
from ProductManager.models import FoodProduct


# Create your views here.

class Homepageview(TemplateView):
    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["role"] = "User"
        context["profile"] = self.request.user.profile

        # ✅ Add products to context
        context["products"] = FoodProduct.objects.all().prefetch_related("images")
        return context


class UserDashboardView(TemplateView):
    template_name =  "core/UserDashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["role"] = "User"
        context["profile"] = self.request.user.profile
        return context


class CaptainDashboardView(TemplateView):
    template_name = "core/DeliveryDashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["role"] = "Delivery Captain"
        context["profile"] = self.request.user.profile
        return context