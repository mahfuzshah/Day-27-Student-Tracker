from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path("register/", registerPage, name="register"),
    path("", loginPage, name="login"),
    path("dashboard/", dashboardPage, name="dashboard"),
    path("logout/", logoutPage, name="logout"),
]
