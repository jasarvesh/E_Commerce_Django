from django.shortcuts import render, get_object_or_404, redirect
from .models import ContactTicket

# View to display the contact tickets
def contact_ticket_list(request):
    # Fetch all contact tickets from the database
    tickets = ContactTicket.objects.all()

    # Pass the tickets to the template
    return render(request, 'usertickets/user_tickets.html', {'tickets': tickets})

# View to delete a specific contact ticket
def delete_contact_ticket(request, ticket_id):
    # Fetch the ticket by ID, or return 404 if not found
    ticket = get_object_or_404(ContactTicket, id=ticket_id)

    # Handle POST request to delete the ticket
    if request.method == 'POST':
        ticket.delete()
        # Redirect to the contact ticket list page after deletion
        return redirect('contact_ticket_list')

    # If not POST, render a confirmation page or redirect to ticket list
    return redirect('contact_ticket_list')
