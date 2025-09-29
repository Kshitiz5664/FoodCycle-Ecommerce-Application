from django.shortcuts import render, redirect, get_object_or_404
import random
from ProfileManager.models import Profile
from ProductManager.models import FoodProduct
from .models import Order
from django.contrib.auth.decorators import login_required

# Create your views here.


@login_required
def confirm_buy_view(request, product_id):
    product = get_object_or_404(FoodProduct, id=product_id)

    if request.method == "POST":
        # Buyer delivery address
        buyer_address = request.user.profile.addresses.filter(address_type="delivery").first()
        if not buyer_address:
            return redirect("address_create")

        # Seller pickup address
        pickup_address = product.seller.profile.addresses.filter(address_type="pickup").first()
        if not pickup_address:
            return redirect("address_create")

        # Get a random delivery captain
        captains = Profile.objects.filter(role="DeliveryCaptian")
        delivery_captain = random.choice(captains).user if captains.exists() else None

        # ✅ Create order with correct fields
        order = Order.objects.create(
            buyer=request.user,         # logged-in user
            seller=product.seller,
            product=product,
            total_price=product.price,  # seller's assigned price
            pickup_address=pickup_address,
            drop_address=buyer_address,
            delivery_man=delivery_captain,
        )

        product.is_sold = True
        product.save()

        return redirect("order_detail", order_id=order.id)

    return render(request, "Buyingmanager/confirmBuy.html", {"product": product})


# Order Detail Page
@login_required
def order_detail_view(request, order_id):
    order = get_object_or_404(Order, id=order_id, buyer=request.user)
    return render(request, "Buyingmanager/OrderDetail.html", {"order": order})

# Order Detail Page
@login_required
def order_detail_view(request, order_id):
    order = get_object_or_404(Order, id=order_id, buyer=request.user)
    return render(request, "Buyingmanager/OrderDetail.html", {"order": order})



# def confirm_buy_view(request, product_id):
#     product = get_object_or_404(FoodProduct, id=product_id)

#     if request.method == "POST":
#         # Example: create an Order object
#         order = Order.objects.create(
#             user=request.user,
#             product=product,
#             quantity=1,   # default 1, can be from form
#             total_price=product.price,
#         )
#         return redirect("order_detail", order_id=order.id)

#     return render(request, "Buyingmanager/confirmBuy.html", {"product": product})



@login_required
def my_orders(request):
    orders = Order.objects.filter(buyer=request.user).order_by("-created_at")
    return render(request, "Buyingmanager/Myorder.html", {"orders": orders})