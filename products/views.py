from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Product, Cart, CartItem


def contact_view(request):
    return render(request, 'contact.html')

def index(request):
    query = request.GET.get('searchKeyword')
    if query:
        products = Product.objects.filter(title__icontains=query)
    else:
        products = Product.objects.all()
    return render(request, 'index.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product-details.html', {'product': product})


@login_required(login_url='login')
def cart_view(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    total_price = sum(item.product.price * item.quantity for item in cart.items.all())
    return render(request, 'cart.html', {'cart': cart, 'total_price': total_price})

@login_required(login_url='login')
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart, _ = Cart.objects.get_or_create(user=request.user)

    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
        item.save()

    messages.success(request, f'"{product.title}" добавлен в корзину.')
    return redirect('cart')

@login_required(login_url='login')
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, pk=item_id, cart__user=request.user)
    item.delete()
    messages.success(request, 'Товар удалён из корзины.')
    return redirect('cart')


@login_required(login_url='login')
def checkout_pay(request):
    cart = get_object_or_404(Cart, user=request.user)
    if cart.items.exists():
        cart.items.all().delete()
        messages.success(request, 'Оплата прошла успешно! Спасибо за покупку.')
        return render(request, 'success.html') 
    
    messages.error(request, 'Ваша корзина пуста.')
    return redirect('index')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('index')
    if request.method == 'POST':
        username  = request.POST.get('username', '').strip()
        password  = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')
        if not username or not password:
            messages.error(request, 'Заполните все поля.')
        elif password != password2:
            messages.error(request, 'Пароли не совпадают.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Пользователь уже существует.')
        else:
            user = User.objects.create_user(username=username, password=password)
            login(request, user)
            return redirect('index')
    return render(request, 'register.html')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('index')
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('index')
        messages.error(request, 'Неверный логин или пароль.')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')