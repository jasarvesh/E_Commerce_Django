from django.urls import path
from . import views

urlpatterns = [
    path('seller-ticketing/',views.sellerticketing ,name="seller_ticketing"),
    path('tickets/delete/<int:ticket_id>/', views.delete_ticket, name='delete_ticket'),
    ]