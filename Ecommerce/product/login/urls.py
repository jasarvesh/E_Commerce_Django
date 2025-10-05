from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path('login/',views.login,name='login'),
    path('',views.start_page,name='start_page'),
    
    path('forgot-password/',views.forgot_password,name="forgot_password"),
    path('verify-otp/', views.verify_otp, name='verify_otp'),
    path('reset-password/',views.reset_password,name="reset_password")

]