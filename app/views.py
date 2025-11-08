from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse
from .models import Product, CartItem, Cart, OrderItem, Order, Payment
from django.contrib.auth.models import User
import uuid

# Home Page
def home_page(request):
    return render(request, 'home.html')

# Login View
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username').strip()
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('index_page')  # Redirect to index.html
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')
    return render(request, 'login.html')

# Register View
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username').strip()
        email = request.POST.get('email').strip()
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')
        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()
        messages.success(request, "Registration successful! Please log in.")
        return redirect('login')
    return render(request, 'register.html')


# Logout View
@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

# Products Page (Only accessible after login)
@login_required
def product_page(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})

# Add Product to Cart
@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_item, created = CartItem.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    messages.success(request, f"{product.name} has been added to your cart!")
    return redirect('product_page', category='men')

# Cart Page
@login_required
def cart_page(request):
    cart_items = CartItem.objects.filter(user=request.user)
    total_amount = sum(item.total_price() for item in cart_items)
    return render(request, 'cart.html', {'cart_items': cart_items, 'total_amount': total_amount})

# Update Cart (Increase/Decrease Quantity)
@login_required
def update_cart(request, cart_id, action):
    cart_item = get_object_or_404(CartItem, id=cart_id, user=request.user)
    if action == 'increase':
        cart_item.quantity += 1
    elif action == 'decrease' and cart_item.quantity > 1:
        cart_item.quantity -= 1
    cart_item.save()
    return redirect('cart_page')

# Remove Product from Cart
@login_required
def remove_from_cart(request, item_id):  # cart_id -> item_id
    cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)
    cart_item.delete()
    return redirect('cart_page')

# Final Payment Page
@login_required
def final_payment(request):
    cart_items = CartItem.objects.filter(user=request.user)
    if not cart_items:
        return redirect('cart_page')
    total_amount = sum(item.product.price * item.quantity for item in cart_items)
    if request.method == 'POST':
        order = Order.objects.create(user=request.user, total_amount=total_amount)
        for item in cart_items:
            OrderItem.objects.create(order=order, product=item.product, quantity=item.quantity, price=item.product.price)
        cart_items.delete()
        return redirect('payment_page')
    return render(request, 'final_payment.html', {'cart_items': cart_items, 'total_amount': total_amount})

# Payment Page

@login_required
def payment_page(request):
    cart_items = CartItem.objects.filter(user=request.user)
    if not cart_items:
        return redirect('cart_page')

    total_amount = sum(item.total_price() for item in cart_items)

    if request.method == "POST":
        payment_method = request.POST.get("payment_method")
        transaction_id = str(uuid.uuid4())

        Payment.objects.create(
            user=request.user,
            total_amount=total_amount,
            payment_method=payment_method,
            transaction_id=transaction_id,
            status="Completed"
        )

        cart_items.delete()
        return redirect('payment_success')

    return render(request, 'payment.html', {
        'cart_items': cart_items,
        'total_amount': total_amount
    })


# Payment Success Page
@login_required
def payment_success(request):
    return render(request, 'payment_success.html')

# Order History
@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'history.html', {'orders': orders})

@login_required
def index_page(request):
    return render(request, 'index.html')

@login_required
def contact_page(request):
    return render(request, 'contact.html')

@login_required
def offer_page(request):
    return render(request, 'offers.html')

def shop_view(request, category="Men"):  # Default category men rakh diya
    if category == "men":
        products = Product.objects.filter(category="Men")
    elif category == "women":
        products = Product.objects.filter(category="Women")
    else:
        products = Product.objects.none()

    return render(request, "products.html", {"products": products, "selected_category": category})

