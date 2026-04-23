from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path('signup/',views.signup,name='signup'),
    path('login/',views.user_login,name='login'),
    path('logout/',views.user_logout,name='logout'),
    path('', views.home, name='home'),
    path('add/<int:id>/', views.add_to_cart, name='add_to_cart'),
     path('remove/<int:id>/', views.remove_from_cart, name='remove_from_cart'),
]