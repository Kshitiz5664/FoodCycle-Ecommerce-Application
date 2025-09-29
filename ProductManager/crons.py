from datetime import date, datetime, timedelta
from django.utils.timezone import now
from .models import FoodProduct, DailyProductUpdate


def cleanup_old_updates():
    """Delete updates older than today at 10 AM IST"""
    yesterday = date.today() - timedelta(days=1)
    DailyProductUpdate.objects.filter(date__lte=yesterday).delete()


def check_updates_and_expiry():
    """Check products for daily update & expiry"""

    today = date.today()

    for product in FoodProduct.objects.filter(is_active=True):
        # If expired → deactivate
        if product.expiry_date < today:
            product.is_active = False
            product.save()
            continue

        # If no update for today by 11 AM → deactivate
        updates_today = product.updates.filter(date=today).exists()
        current_hour = now().astimezone().hour  # timezone-aware
        if not updates_today and current_hour >= 11:
            product.is_active = False
            product.save()
