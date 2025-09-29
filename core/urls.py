from django.urls import path
from . import views


urlpatterns = [
    path("user/dashboard/", views.UserDashboardView.as_view(), name="user_dashboard"),
    path("captain/dashboard/", views.CaptainDashboardView.as_view(), name="captain_dashboard"),
    path("home/", views.Homepageview.as_view(), name="home"),
    
]

