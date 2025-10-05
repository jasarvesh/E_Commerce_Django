from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
	 path('product-category/', views.product_category_view, name='product_category'),
	 path('product-type/', views.product_type_view, name='product_type'),
	]