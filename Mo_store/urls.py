from django.urls import path
from .views import *

urlpatterns = [
    path("home/", product_list.as_view(), name="home"),
    path("detial/<int:pk>/", detail.as_view(), name="detail"),
    path("login/", login.as_view(), name="login"),
    path("logout/", logout.as_view(), name="logout"),
    path("register/",Register.as_view(),name="register"),
]
