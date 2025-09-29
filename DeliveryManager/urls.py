from django.urls import path
from . import views

urlpatterns = [
    path("delivery/orders/", views.delivery_orders, name="delivery_orders"),
    path("delivery/orders/<int:pk>/", views.order_detail, name="order_detail"),
    path("delivery/orders/<int:pk>/status/<str:new_status>/", views.update_status, name="update_status"),
    path("delivery/orders/<int:pk>/map/", views.view_order_map, name="view_order_map"),
    path("delivery/completed/", views.completed_deliveries, name="completed_deliveries"),
]
