from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.superuser_login, name="login"),
    path("logout/", views.superuser_logout, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),

    # Customers CRUD
    path("customers/", views.customer_list, name="customer_list"),
    path("customers/add/", views.customer_add, name="customer_add"),
    path("customers/<int:pk>/edit/", views.customer_update, name="customer_update"),
    path("customers/<int:pk>/delete/", views.customer_delete, name="customer_delete"),
]
