from django.shortcuts import render, redirect
from .models import Contact
from login.views import update_activity
from django.utils import timezone
from datetime import datetime, timedelta
from login.models import ActivityStatus

def contact(request):
    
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
            name = request.POST.get('name')
            email = request.POST.get('email')
            message = request.POST.get('message')

            # Save to database
            Contact.objects.create(name=name, email=email, message=message)
            return redirect('contact')  # Replace with your success page

        return render(request, 'contact/contact.html',{'username':username,'is_buyer_logged_in':is_buyer_logged_in})
