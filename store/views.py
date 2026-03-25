import json
from django.http import JsonResponse
from .models import Order, OrderItem
from django.shortcuts import render
from .models import Product
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout

def store(request):
    search = request.GET.get('search')
    category = request.GET.get('category')
    products = Product.objects.all()
    if search:
        products = products.filter(name__icontains=search)

    if category:
        products = products.filter(category=category)

    context = {

        'products': products

    }
    return render(request, 'store.html', {'products': products})

def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, 'product.html', {'product': product})

def cart(request):
    return render(request, 'cart.html')

def register(request):
    form = UserCreationForm()

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('store')

    return render(request, 'register.html', {'form': form})

def user_login(request):

    form = AuthenticationForm()

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('store')

    return render(request, 'login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('store')

def checkout(request):

    return render(request,'checkout.html')


def success(request):

    return render(request,'success.html')

def save_order(request):

    if request.method == "POST":

        data = json.loads(request.body)

        total = 0

        order = Order.objects.create(total_price=0)

        for item in data:

            OrderItem.objects.create(

                order=order,

                product_name=item["name"],

                price=item["price"],

                quantity=item["quantity"]

            )

            total += item["price"] * item["quantity"]

        order.total_price = total
        order.save()

        return JsonResponse({"status":"success"})