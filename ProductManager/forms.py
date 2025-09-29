from django import forms
from .models import FoodProduct, DailyProductUpdate, ProductImage
from django.forms import inlineformset_factory

class AddProductForm(forms.ModelForm):
    class Meta:
        model  = FoodProduct
        fields = ['name','category','description','highlight','quantity','price','expiry_date']
        widgets = {
            'expiry_date': forms.DateInput(attrs={'type': 'date'}),
        }
ProductImageFormSet = inlineformset_factory(
    FoodProduct,            # parent model
    ProductImage,           # child model
    fields=["image"],       # only the image field
    extra=3,                # show 3 upload fields by default
    can_delete=True
)
        
 
 
        
class UpdateProductForm(forms.ModelForm):
    class Meta:
        model  = DailyProductUpdate
        fields = ['Status','description','highlight']
        
UpdateImageFormSet = inlineformset_factory(
    DailyProductUpdate,
    ProductImage,
    fields=["image"],
    extra=3,
    can_delete=True
)
        
        
class ProductImageForm(forms.ModelForm):
    class Meta:
        model  = ProductImage
        fields = ['image']