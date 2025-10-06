from django.urls import path,include
from . import views

urlpatterns = [
  path('register/', views.register),
  path('login/', views.user_login,name="login"),
  path('index/', views.index,name="index"),
]