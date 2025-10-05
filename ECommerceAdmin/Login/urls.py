from django.urls import path
from . import views

urlpatterns = [
    path('',views.login,name='login'),
    path('register/', views.register, name="register"),
     path('forgot-password/',views.forgot_password,name="forgot_password"),
    path('verify-otp/', views.verify_otp, name='verify_otp'),
    path('logout/',views.logout,name="logout"),
    path('reset-password/',views.reset_password,name="reset_password"),
     path('admin-reset-password/',views.admin_reset_password,name="admin_reset_password"),
]