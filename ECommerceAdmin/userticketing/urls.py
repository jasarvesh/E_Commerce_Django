# urls.py
from django.urls import path
from . import views  # Make sure you import the views

urlpatterns = [
    path('contact-tickets/', views.contact_ticket_list, name='contact_ticket_list'),
    path('contact-tickets/delete/<int:ticket_id>/', views.delete_contact_ticket, name='delete_contact_ticket'),
]
