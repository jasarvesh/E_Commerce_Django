from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Ticket

# View to display all tickets
def ticket_list_view(request):
    tickets = Ticket.objects.all().order_by('-created_date', '-created_time')
    return render(request, 'seller_ticket/seller_ticket.html', {'tickets': tickets})

# View to delete a specific ticket
def delete_ticket_view(request, ticket_id):
    if request.method == 'POST':
        ticket = get_object_or_404(Ticket, id=ticket_id)
        ticket.delete()
        messages.success(request, f"Ticket #{ticket.ticket_id} deleted successfully.")
    return redirect('seller_ticket')  # Ensure 'ticket_list' is your URL name
