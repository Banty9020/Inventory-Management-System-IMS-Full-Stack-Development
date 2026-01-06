# inventory_project2/inventory_app/forms.py
from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "name",
            "description",
            "price",
            "quantity",
            "image",
        ]  # <-- Add 'image' here
