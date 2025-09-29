from django.shortcuts import render
from django.conf import settings
from django.shortcuts import redirect, get_object_or_404

# Create your views here.

import stripe
from django.conf import settings
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from ProductManager.models import FoodProduct

from django.http import HttpResponse

from django.shortcuts import render, redirect, get_object_or_404
from Buyingmanager.models import Order  # or Product model, depending on your setup




stripe.api_key = settings.STRIPE_SECRET_KEY


@login_required
def create_checkout_session(request, product_id):
    product = get_object_or_404(FoodProduct, id=product_id)
    YOUR_DOMAIN = "http://127.0.0.1:8080/"

    session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        line_items=[{
            "price_data": {
                "currency": "inr",
                "unit_amount": int(product.price * 100),
                "product_data": {"name": product.name},
            },
            "quantity": 1,
        }],
        mode="payment",
        success_url=YOUR_DOMAIN + "success/?session_id={CHECKOUT_SESSION_ID}",
        cancel_url=YOUR_DOMAIN + "cancel/",
        metadata={"product_id": product.id}  # 👈 important
    )

    return redirect(session.url)


@login_required
def success(request):
    session_id = request.GET.get("session_id")
    session = stripe.checkout.Session.retrieve(session_id)

    # Get the product_id from metadata
    product_id = session.metadata.get("product_id") 

    return render(request, "Payment/Success.html", {"product_id": product_id})




def cancel(request):
    return HttpResponse("Payment Canceled ❌")
