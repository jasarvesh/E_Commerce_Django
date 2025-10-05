from django.shortcuts import render, redirect,get_object_or_404
from django.utils.timezone import now
from .models import Ticket  # Import the Ticket model
from login.views import update_activity
from django.utils import timezone
from datetime import datetime, timedelta
from login.models import ActivityStatus

def sellerticketing(request):
    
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
        if request.method == "POST":
            title = request.POST.get("title")
            issue_type = request.POST.get("issue_type")
            description = request.POST.get("description")
            attachment = request.FILES.get("agreement_upload")  # For file uploads
            created_date = now().date()
            created_time = now().time()

            # Save the data to the database with nullable fields explicitly set to None
            ticket = Ticket(
                title=title,
                issue_type=issue_type,
                description=description,
                attachment=attachment.read() if attachment else None,  # Save file as binary
                created_date=created_date,
                created_time=created_time,
                login_id=request.session.get('user_id',None),
                closed_date=None,
                closed_time=None,
                assigned_to=None,
                company_name=None,
                levels=1,
                attribute1=None,
                attribute2=None,
                attribute3=None,
                attribute4=None,
                attribute5=None,
            )
            ticket.save()

            return redirect("seller_ticketing")  # Redirect to the same page or a confirmation page

        # Retrieve tickets and order by latest created_date and created_time
        tickets = Ticket.objects.filter(login_id = request.session.get('user_id',None)).order_by('-created_date', '-created_time')

        return render(request, "sellerticketing/seller_ticketing.html", {"tickets": tickets,'username':username,'is_buyer_logged_in':is_buyer_logged_in})

def delete_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    if request.method == "POST":
        ticket.delete()
        return redirect('seller_ticketing')  # Replace with your view name for the ticket page
    return redirect('seller_ticketing')


