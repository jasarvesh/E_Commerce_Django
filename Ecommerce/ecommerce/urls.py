"""
URL configuration for ecommerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from product import views

urlpatterns = [
    path("",views.homepage,name='homepage'),
    path('admin/', admin.site.urls),
    path('login/',include('login.urls')),
    path('product/',include('product.urls')),
    path('faq/',include('faq.urls')),
    path('details/',include('details.urls')),
    path('contact/',include('contact.urls')),
    path('sellerticketing/', include('sellerticketing.urls')),
    path('usertickets/',include('usertickets.urls')),
    path('profile/', include('Profile.urls')),
    path('product_review/', include('product_review.urls')),
]
