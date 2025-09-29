from django.urls import path
from . import views

urlpatterns = [
    path("buy/<int:product_id>/", views.confirm_buy_view, name="buy"),
    path("order/<int:order_id>/", views.order_detail_view, name="order_detail"),
    path("confirmbuy/<int:product_id>/", views.confirm_buy_view, name="confirmBuy"),
    path("MyOrder/",views.my_orders,name="MyOrder")
]