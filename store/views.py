from django.shortcuts import render, get_object_or_404
from .models import Product
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Product, Cart, Order, OrderItem

from django.db.models import Q

def home(request):

    products = Product.objects.all()

    categories = Product.objects.values_list(
        'category',
        flat=True
    ).distinct()

    query = request.GET.get('q')
    category = request.GET.get('category')

    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )

    if category:
        products = products.filter(category=category)

    return render(request, 'store/home.html', {
        'products': products,
        'categories': categories
    })

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'store/product_detail.html', {'product': product})

@login_required
def add_to_cart(request, id):

    product = get_object_or_404(Product, id=id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')


@login_required
def cart(request):

    items = Cart.objects.filter(user=request.user)

    total = 0

    for item in items:
        total += item.product.price * item.quantity

    return render(request, "store/cart.html", {
        "items": items,
        "total": total
    })
    
@login_required
def checkout(request):

    cart_items = Cart.objects.filter(user=request.user)

    if not cart_items.exists():
        return redirect("cart")

    order = Order.objects.create(user=request.user)

    for item in cart_items:

        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity
        )

    cart_items.delete()

    return redirect("orders")


@login_required
def orders(request):

    orders = Order.objects.filter(user=request.user).order_by("-created_at")

    return render(
        request,
        "store/orders.html",
        {
            "orders": orders
        }
    )