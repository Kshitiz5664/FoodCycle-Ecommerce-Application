from django.shortcuts import render, reverse , redirect
from django.views.generic import  CreateView
from .models import FoodProduct, DailyProductUpdate, ProductImage
from .forms import AddProductForm, UpdateProductForm, ProductImageForm, ProductImageFormSet, UpdateImageFormSet
from django.urls import reverse_lazy
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


# Create your views here.

class ProductWithImagesCreateView(CreateView):
    model = FoodProduct
    form_class = AddProductForm
    template_name = "ProductManager/addproduct.html"
    success_url = reverse_lazy("Myproducts")

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.request.POST:
            data["formset"] = ProductImageFormSet(self.request.POST, self.request.FILES)
        else:
            data["formset"] = ProductImageFormSet()
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        formset = context["formset"]

        if form.is_valid() and formset.is_valid():
            form.instance.seller = self.request.user
            self.object = form.save()

            images = formset.save(commit=False)
            for img in images:
                img.product = self.object
                img.save()

            return redirect(self.success_url)
        else:
            return self.render_to_response(self.get_context_data(form=form))

    
    
    
class ImageUploadView(CreateView):
    model =  ProductImage
    form_class = ProductImageForm
    template_name = "ProductManager/addproduct.html"
    success_url = reverse_lazy('Myproducts')
    
    def form_valid(self, form):
        product_id = self.kwargs.get("product_id")
        update_id = self.kwargs.get("update_id")

        if product_id:
            form.instance.product = get_object_or_404(FoodProduct, id=product_id)
        if update_id:
            form.instance.update = get_object_or_404(DailyProductUpdate, id=update_id)

        return super().form_valid(form)
    
    



class ProductUpdateView(CreateView):
    model = DailyProductUpdate
    form_class = UpdateProductForm
    template_name = "ProductManager/statusUpdateDaily.html"

    def dispatch(self, request, *args, **kwargs):
        self.product = get_object_or_404(FoodProduct, id=kwargs["product_id"])
        if self.product.seller != request.user:
            raise PermissionDenied("You are not allowed to update this product")
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context["formset"] = UpdateImageFormSet(self.request.POST, self.request.FILES)
        else:
            context["formset"] = UpdateImageFormSet()
        context["product"] = self.product
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        formset = context["formset"]

        form.instance.product = self.product

        if form.is_valid() and formset.is_valid():
            self.object = form.save()

            images = formset.save(commit=False)
            for img in images:
                img.update = self.object   # link to the update
                img.product = self.product # link to the product too
                img.save()

            return redirect(self.get_success_url())

        return self.render_to_response(context)

    def get_success_url(self):
        return reverse("Myproducts")
    
@login_required
def my_products(request):
    products = FoodProduct.objects.filter(seller=request.user).prefetch_related("images", "updates")
    return render(request, "ProductManager/listUserProduct.html", {"products": products})
    


def product_detail(request, product_id):
    product = get_object_or_404(
        FoodProduct.objects.prefetch_related("images", "updates__images"),
        id=product_id
    )
    return render(request, "ProductManager/DetailProduct", {"product": product})
