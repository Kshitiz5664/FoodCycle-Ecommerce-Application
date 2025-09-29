from django.urls import path
from . import views 


urlpatterns = [
   path('addProduct/',views.ProductWithImagesCreateView.as_view(),name='addProduct'),
   path('image/',views.ImageUploadView.as_view(),name='addImage'),
   path("product/<int:product_id>/update/", views.ProductUpdateView.as_view(), name="product_update"),
   path("myproducts/", views.my_products, name="Myproducts"),
   path("product/<int:product_id>/detail/", views.product_detail, name="product_detail"),

]
