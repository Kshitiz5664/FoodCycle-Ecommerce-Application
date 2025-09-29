from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from Buyingmanager.models import Order 


# Utility function to check delivery captain role
def is_delivery_captain(user):
    return hasattr(user, "profile") and user.profile.role == "DeliveryCaptian"


@login_required
def delivery_orders(request):
    """List all orders assigned to the delivery captain"""
    if not is_delivery_captain(request.user):
        return HttpResponseForbidden("You are not authorized to view this page.")

    orders = (
        Order.objects.filter(delivery_man=request.user)
        .select_related("buyer", "seller", "product", "pickup_address", "drop_address")
        .order_by("-created_at")
    )
    return render(request, "DeliveryManager/delivery_orders.html", {"orders": orders})


@login_required
def order_detail(request, pk):
    """Detailed view of a single order"""
    if not is_delivery_captain(request.user):
        return HttpResponseForbidden("You are not authorized to view this page.")

    order = get_object_or_404(Order, pk=pk, delivery_man=request.user)
    return render(request, "DeliveryManager/order_detail.html", {"order": order})


@login_required
def update_status(request, pk, new_status):
    """Update order status by delivery captain"""
    if not is_delivery_captain(request.user):
        return HttpResponseForbidden("You are not authorized to perform this action.")

    order = get_object_or_404(Order, pk=pk, delivery_man=request.user)

    if new_status in dict(Order.STATUS_CHOICES):
        order.status = new_status
        order.save()

    return redirect("order_detail", pk=order.pk)


@login_required
def view_order_map(request, pk):
    order = get_object_or_404(Order, pk=pk, delivery_man=request.user)

    # Protect against missing coordinates
    pickup_lat = order.pickup_address.latitude or 0
    pickup_lng = order.pickup_address.longitude or 0
    drop_lat = order.drop_address.latitude or 0
    drop_lng = order.drop_address.longitude or 0

    context = {
        "order": order,
        "pickup_lat": pickup_lat,
        "pickup_lng": pickup_lng,
        "drop_lat": drop_lat,
        "drop_lng": drop_lng,
    }
    return render(request, "DeliveryManager/order_map.html", context)




def completed_deliveries(request):
    orders = Order.objects.filter(status="completed").select_related("buyer", "seller", "pickup_address", "drop_address")
    return render(request, "DeliveryManager/completed_deliveries.html", {"orders": orders})

