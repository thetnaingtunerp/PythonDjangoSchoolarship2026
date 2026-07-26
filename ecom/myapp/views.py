from django.shortcuts import render, redirect

from .models import *

# Create your views here.
def home(request):
    products = Product.objects.all()
    cart_items = Cart.objects.all()
    # cart_total = sum(item.product.price * item.quantity for item in cart_items)
    total_price = 0
    for item in cart_items:
        total_price += item.product.price * item.quantity

    return render(request, 'index.html', {'products': products, 'cart_items': cart_items, 'total_price': total_price})

def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)
    cart_item, created = Cart.objects.get_or_create(product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    cart_items = Cart.objects.all()
    return redirect('home')

def view_cart(request):
    cart_items = Cart.objects.all()
    return render(request, 'cart.html', {'cart_items': cart_items})


def checkout(request):
    for item in Cart.objects.all():
        SaleReport.objects.create(
            product=item.product,
            quantity_sold=item.quantity,
            subtotal=item.product.price * item.quantity
        )
    Cart.objects.all().delete()
    return redirect('home')

def remove_from_cart(request, product_id):
    cart_item = Cart.objects.get(product_id=product_id)
    cart_item.delete()
    return redirect('home')