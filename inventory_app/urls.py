# inventory_project2/inventory_app/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("login/", views.user_login, name="login"),
    path("products/", views.product_list, name="product_list"),
    path("products/add/", views.add_product, name="add_product"),
    path("products/edit/<int:pk>/", views.edit_product, name="edit_product"),
    path("reports/", views.reports, name="reports"),
    # Add this line for your custom logout view
    path(
        "logout/", views.user_logout, name="logout"
    ),  # Ensure your view is named user_logout
]


# For site admin ----
# http://127.0.0.1:8000/admin/


# For user website ------
# http://127.0.0.1:8000/
