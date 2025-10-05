from django.urls import path
from . import views

urlpatterns= [
    path('profile/',views.profile_details,name= "profiledetails"),
    path('user-profile/',views.user_profile, name="user_profile"),
     path('edit-profile/',views.edit_profile, name="edit_profile"),
    path('change-email/',views.change_email, name="change_email"),
    path('confirmation/<str:data>/',views.confirmation, name="confirmation"),
    path('send-otp/<str:data>/', views.send_otp, name='send_otp'),
    path('verify-otp-for-changes/<str:data>/', views.verify_otp_for_changes, name='verify_otp_for_changes'),
    path('change-password/',views.change_password,name="change_password"),
     path('change-phone/',views.change_phone,name="change_phone"),
    ]