from .models import Cart


def cart_item_count(request):
    """Makes {{ cart_item_count }} available in every template (e.g. for navbar badge)."""
    if request.user.is_authenticated:
        cart = Cart.objects.filter(user=request.user).first()
        return {'cart_item_count': cart.total_items if cart else 0}
    return {'cart_item_count': 0}
