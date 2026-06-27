from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import stripe

from .models import Category, Product, Cart, CartItem, Order, OrderItem

stripe.api_key = settings.STRIPE_SECRET_KEY


def home(request):
    """Homepage: shows all active products, with optional search and category filter."""
    products = Product.objects.filter(is_active=True)
    categories = Category.objects.all()

    query = request.GET.get('q')
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))

    category_slug = request.GET.get('category')
    if category_slug:
        products = products.filter(category__slug=category_slug)

    context = {
        'products': products,
        'categories': categories,
        'query': query or '',
        'selected_category': category_slug or '',
    }
    return render(request, 'store/home.html', context)


def products_by_category(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category, is_active=True)
    return render(request, 'store/home.html', {
        'products': products,
        'categories': Category.objects.all(),
        'selected_category': slug,
        'current_category_name': category.name,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    related = Product.objects.filter(category=product.category, is_active=True).exclude(id=product.id)[:4]
    return render(request, 'store/product_detail.html', {'product': product, 'related': related})


def _get_or_create_cart(request):
    """Every logged-in user gets exactly one Cart row."""
    cart, _ = Cart.objects.get_or_create(user=request.user)
    return cart


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    cart = _get_or_create_cart(request)

    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
    item.save()

    messages.success(request, f"Added '{product.name}' to your cart.")
    return redirect(request.META.get('HTTP_REFERER', 'home'))


@login_required
def view_cart(request):
    cart = _get_or_create_cart(request)
    return render(request, 'store/cart.html', {'cart': cart})


@login_required
def update_cart_item(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    action = request.POST.get('action')

    if action == 'increase':
        item.quantity += 1
        item.save()
    elif action == 'decrease':
        item.quantity -= 1
        if item.quantity <= 0:
            item.delete()
        else:
            item.save()
    elif action == 'remove':
        item.delete()

    return redirect('view_cart')


@login_required
def checkout(request):
    cart = _get_or_create_cart(request)
    if cart.total_items == 0:
        messages.warning(request, "Your cart is empty.")
        return redirect('home')

    if request.method == 'POST':
        # Create the Order from form data + cart contents
        order = Order.objects.create(
            user=request.user,
            full_name=request.POST.get('full_name'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            postal_code=request.POST.get('postal_code'),
            phone=request.POST.get('phone'),
            status='pending',
        )
        for cart_item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                price=cart_item.product.price,
                quantity=cart_item.quantity,
            )
        # Move on to payment page for this order
        return redirect('payment', order_id=order.id)

    return render(request, 'store/checkout.html', {'cart': cart})


@login_required
def payment(request, order_id):
    """Creates a Stripe Checkout Session (test mode) for the given order."""
    order = get_object_or_404(Order, id=order_id, user=request.user)

    if order.status != 'pending':
        return redirect('order_detail', order_id=order.id)

    line_items = [{
        'price_data': {
            'currency': 'inr',
            'product_data': {'name': item.product.name if item.product else 'Product'},
            'unit_amount': int(item.price * 100),  # Stripe expects amount in paise/cents
        },
        'quantity': item.quantity,
    } for item in order.items.all()]

    checkout_session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=line_items,
        mode='payment',
        success_url=request.build_absolute_uri(f'/order/{order.id}/success/'),
        cancel_url=request.build_absolute_uri(f'/order/{order.id}/'),
        metadata={'order_id': order.id},
    )
    return redirect(checkout_session.url, permanent=False)


@login_required
def payment_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    if order.status == 'pending':
        order.status = 'paid'
        order.save()
        # Clear the cart now that payment succeeded
        Cart.objects.filter(user=request.user).first().items.all().delete()
    return render(request, 'store/order_success.html', {'order': order})


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'store/order_detail.html', {'order': order})


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'store/order_history.html', {'orders': orders})
