from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import user_passes_test
from .models import Customer

# decorator for superuser only
def superuser_required(view_func):
    return user_passes_test(lambda u: u.is_superuser)(view_func)

def superuser_login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user and user.is_superuser:
            login(request, user)
            return redirect("dashboard")
        return render(request, "login.html", {"error": "Invalid credentials or not superuser"})
    return render(request, "login.html")

def superuser_logout(request):
    logout(request)
    return redirect("login")

@superuser_required
def dashboard(request):
    return render(request, "dashboard.html")

# Customers CRUD
@superuser_required
def customer_list(request):
    customers = Customer.objects.all()
    return render(request, "customer_list.html", {"customers": customers})

@superuser_required
def customer_add(request):
    if request.method == "POST":
        name = request.POST["name"]
        email = request.POST["email"]
        phone = request.POST["phone"]
        Customer.objects.create(name=name, email=email, phone=phone)
        return redirect("customer_list")
    return render(request, "customer_form.html")

@superuser_required
def customer_update(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == "POST":
        customer.name = request.POST["name"]
        customer.email = request.POST["email"]
        customer.phone = request.POST["phone"]
        customer.save()
        return redirect("customer_list")
    return render(request, "customer_form.html", {"customer": customer})

@superuser_required
def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == "POST":
        customer.delete()
        return redirect("customer_list")
    return render(request, "customer_confirm_delete.html", {"customer": customer})
