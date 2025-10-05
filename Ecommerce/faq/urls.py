from django.urls import path
from . import views

urlpatterns =[
    path("faq-main/",views.faqmain , name="faq_main"),
    ]