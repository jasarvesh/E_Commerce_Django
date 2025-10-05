from django.urls import path
from . import views

urlpatterns = [
    path('contact-tickets/', views.user_contact_ticketing, name='user_contact_ticketing'),
   path('tickets/', views.contact_ticket_list, name='contact_ticket_list'),  # View all tickets
    path('tickets/delete/<int:ticket_id>/', views.delete_contact_ticket, name='delete_contact_ticket'),  # Delete a ticket

]
