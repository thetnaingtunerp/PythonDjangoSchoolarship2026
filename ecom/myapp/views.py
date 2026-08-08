from django.shortcuts import render, redirect
from django.http import JsonResponse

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
    name = request.GET.get('name')
    phone = request.GET.get('phone')
    sale_inv = SaleInv.objects.create(name=name, phone=phone)
    for item in Cart.objects.all():
        SaleReport.objects.create(
            invoice=sale_inv,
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


def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, 'product_detail.html', {'product': product})


def product_list_api(request):
    products = Product.objects.all()
    product_list = []
    for product in products:
        product_list.append({
            'id': product.id,
            'name': product.name,
            'description': product.description,
            'discount_price': str(product.discount_price),
            'price': str(product.price),
            'stock': product.stock,
        })
    return JsonResponse(product_list, safe=False, status=200)


def product_view(request):
    return render(request, 'productlist.html')