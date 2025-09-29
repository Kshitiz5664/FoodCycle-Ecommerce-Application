from django.contrib import admin
from .models import FoodProduct, DailyProductUpdate, ProductImage

# Register your models here.

admin.site.register(FoodProduct)
admin.site.register(DailyProductUpdate)
admin.site.register(ProductImage)

