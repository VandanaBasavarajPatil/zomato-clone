from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from restaurants.models import FoodItem

# Create your views here.

def signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        # create user
        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')   # after signup go to login

    return render(request, 'users/signup.html')
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        print("USERNAME:", username)
        print("PASSWORD:", password)

        user = authenticate(request, username=username, password=password)

        print("AUTH RESULT:", user)

        if user is not None:
            login(request, user)

            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)

            return redirect('home')

        else:
            return render(request, 'users/login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'users/login.html')
def user_logout(request):
    logout(request)   # destroy session
    return redirect('login')

@login_required
@login_required
def home(request):
    category = request.GET.get('type')

    if category in ['veg', 'nonveg']:
        items = FoodItem.objects.filter(category=category)
    else:
        items = []

    cart = request.session.get('cart', {})
    items_with_qty = []
    total = 0

    for item in items:
        qty = cart.get(str(item.id), 0)
        total += item.price * qty

        items_with_qty.append({
            'item': item,
            'qty': qty
        })

    return render(request, 'users/home.html', {
        'items_with_qty': items_with_qty,
        'total': total
    })

def add_to_cart(request, id):
    cart = request.session.get('cart', {})

    if str(id) in cart:
        cart[str(id)] += 1
    else:
        cart[str(id)] = 1

    request.session['cart'] = cart

    category = request.GET.get('type')
    if category:
        return redirect(f"/?type={category}")

    return redirect('home')

def remove_from_cart(request, id):
    cart = request.session.get('cart', {})

    if str(id) in cart:
        cart[str(id)] -= 1
        if cart[str(id)] <= 0:
            del cart[str(id)]

    request.session['cart'] = cart

    category = request.GET.get('type')
    if category:
        return redirect(f"/?type={category}")

    return redirect('home')

