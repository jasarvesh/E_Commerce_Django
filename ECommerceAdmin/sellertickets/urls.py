from django.urls import path
from . import views

urlpatterns=[
    path('tickets/', views.ticket_list_view, name='seller_ticket'),
    path('tickets/delete/<int:ticket_id>/', views.delete_ticket_view, name='delete_ticket'),
    ]