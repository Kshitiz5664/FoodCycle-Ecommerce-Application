from django.urls import path
from . import views


urlpatterns = [
    path('',views.index, name='index'),
    path('Register/',views.SignUpView.as_view(), name="Register"),
    path('Greet/',views.greetView,name="Greet"),
    path('Login/',views.loginView.as_view(),name="Login"),
    path("logout/", views.logout_view, name="logout"),
]
