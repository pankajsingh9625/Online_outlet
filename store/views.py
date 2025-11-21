from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from .models import Product, Category
from django.contrib import messages

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    # Create a cart in the session if it doesn’t exist
    cart = request.session.get('cart', {})

    # Add or update quantity
    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
    else:
        cart[str(product_id)] = {
            'name': product.name,
            'price': float(product.price),
            'quantity': 1,
            'image': product.image.url if product.image else '',
        }

    # Save the cart back to the session
    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart_detail')

    
def cart_detail(request):
    cart = request.session.get('cart', {})
    total_price = sum(item['price'] * item['quantity'] for item in cart.values())

    return render(request, 'store/cart.html', {
        'cart': cart,
        'total_price': total_price
    })

def home(request):
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    products = Product.objects.all()
    cart = request.session.get('cart', {})
    cart_count = sum(item['quantity'] for item in cart.values())
    return render(request, 'store/home.html', {'products': products, 'cart_count': cart_count})
    return render(request, 'store/home.html', {'categories': categories, 'products': products})

    

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'store/product_detail.html', {'product': product})

def product_list(request):
    products = Product.objects.all()
    return render(request, 'store/product_list.html', {'products': products})

from django.shortcuts import redirect
from store.models import Product

def update_cart(request, product_id):
    cart = request.session.get('cart', {})
    action = request.POST.get('action')
    
    if str(product_id) in cart:
        if action == 'increase':
            cart[str(product_id)]['quantity'] += 1
        elif action == 'decrease':
            cart[str(product_id)]['quantity'] = max(cart[str(product_id)]['quantity'] - 1, 1)
    
    request.session['cart'] = cart
    return redirect('cart')

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart.pop(str(product_id), None)
    request.session['cart'] = cart
    return redirect('cart')
