# inventory_project2/inventory_app/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import (
    authenticate,
    login,
    logout,
)  # Make sure 'logout' is imported
from django.contrib import messages
from django.db.models import Sum

from .models import Product
from .forms import ProductForm


# Example login view (add basic authentication logic)
def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome, {username}!")
            return redirect("dashboard")  # Redirect to dashboard after successful login
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, "registration/login.html")  # Ensure this path is correct


# Example dashboard view (requires login)
@login_required
def dashboard(request):
    return render(request, "dashboard.html")


# Product list view
@login_required
def product_list(request):
    products = Product.objects.all().order_by("name")  # Retrieve all products
    return render(request, "product_list.html", {"products": products})


# Add product view
@login_required
def add_product(request):
    if request.method == "POST":
        # Pass request.FILES for image uploads
        form = ProductForm(request.POST, request.FILES)  # <-- Modified line
        if form.is_valid():
            form.save()
            messages.success(request, "Product added successfully!")
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "add_product.html", {"form": form})


# Edit product view
@login_required
def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        # Pass request.FILES for image uploads
        form = ProductForm(
            request.POST, request.FILES, instance=product
        )  # <-- Modified line
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully!")
            return redirect("product_list")
    else:
        form = ProductForm(instance=product)
    return render(request, "edit_product.html", {"form": form, "product": product})


# Deshboard view
@login_required
def dashboard(request):
    # Define your low stock threshold
    LOW_STOCK_THRESHOLD = (
        10  # Products with quantity <= 10 will be considered low stock
    )

    # Fetch dynamic data
    total_products = Product.objects.count()  # Count all products
    low_stock_items = Product.objects.filter(
        quantity__lte=LOW_STOCK_THRESHOLD
    ).count()  # Count products below threshold
    total_value_sum = Product.objects.aggregate(total_val=Sum("price"))[
        "total_val"
    ]  # Sum of all product prices (can be improved)

    # Calculate total value: (quantity * price) for each product
    total_inventory_value = 0
    for product in Product.objects.all():
        total_inventory_value += (
            product.quantity * product.price if product.price is not None else 0
        )  # Handle None price

    # Pass the data to the template
    context = {
        "total_products": total_products,
        "low_stock_items": low_stock_items,
        "total_inventory_value": f"${total_inventory_value:,.2f}",  # Format as currency
    }
    return render(request, "dashboard.html", context)


# Example reports view


@login_required
def reports(request):
    LOW_STOCK_THRESHOLD = 10  # Define your low stock threshold here

    # Stock Level Report Data: All products ordered by name
    all_products = Product.objects.all().order_by("name")

    # Low Stock Alerts Data: Products with quantity at or below the threshold
    low_stock_products = Product.objects.filter(
        quantity__lte=LOW_STOCK_THRESHOLD
    ).order_by("name")

    # You could add logic for Sales Report here if you had a Sales model:
    # sales_data = Sales.objects.all().order_by('-date') # Example

    context = {
        "all_products": all_products,
        "low_stock_products": low_stock_products,
        "low_stock_threshold": LOW_STOCK_THRESHOLD,  # Pass threshold to template for display
        # 'sales_data': sales_data, # Include if you implement sales
    }
    return render(request, "reports.html", context)


# Basic logout view
def user_logout(request):
    logout(request)
    messages.info(request, "You have successfully logged out.")
    return redirect("login")  # Redirect to login page after logout
