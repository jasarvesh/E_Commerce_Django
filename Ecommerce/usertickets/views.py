from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactTicket
from django.core.exceptions import ValidationError
from login.views import update_activity
from django.utils import timezone
from datetime import datetime, timedelta
from login.models import ActivityStatus

def user_contact_ticketing(request):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        update_activity(request)
        is_buyer_logged_in = None
        if user_id:
            is_buyer_logged_in = user_id[:3] == 'BUY'
        username = request.session.get('username')
        if request.method == 'POST':
            full_name = request.POST.get('full_name')
            email = request.POST.get('email')
            subject = request.POST.get('subject')
            message = request.POST.get('message')
            category = request.POST.get('category')

            ticket = ContactTicket(
                full_name=full_name,
                email=email,
                subject=subject,
                message=message,
                category=category
            )

            try:
                ticket.full_clean()  # Run validators from model
                ticket.save()
                messages.success(request, "Your ticket has been submitted successfully.")
                return redirect('user_contact_ticketing')  # redirect to clear POST
            except ValidationError as e:
                for field, errors in e.message_dict.items():
                    for error in errors:
                        messages.error(request, f"{field}: {error}")

        tickets = ContactTicket.objects.order_by('-submitted_date', '-submitted_time')
        return render(request, 'userticketing/user_ticketing.html', {'tickets': tickets,'username':username,'is_buyer_logged_in':is_buyer_logged_in})


def contact_ticket_list(request):
    update_activity(request)
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        # Retrieve all contact tickets from the database
        tickets = ContactTicket.objects.all()
        is_buyer_logged_in = None
        if user_id:
            is_buyer_logged_in = user_id[:3] == 'BUY'
        # Render the 'contact_ticket_list.html' template, passing the tickets to it
        return render(request, 'userticketing/ticketsdisplay.html', {'tickets': tickets,'is_buyer_logged_in':is_buyer_logged_in})


def delete_contact_ticket(request, ticket_id):
    try:
        # Find the contact ticket by ID and delete it
        ticket = ContactTicket.objects.get(id=ticket_id)
        ticket.delete()

        # Provide a success message and redirect back to the contact ticket list
        messages.success(request, 'Ticket deleted successfully.')
    except ContactTicket.DoesNotExist:
        # If the ticket does not exist, show an error message
        messages.error(request, 'Ticket not found.')

    return redirect('contact_ticket_list')