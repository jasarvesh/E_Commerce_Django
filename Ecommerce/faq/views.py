from django.shortcuts import render, redirect

from faq.models import Questions
from login.views import update_activity
from django.utils import timezone
from datetime import datetime, timedelta
from login.models import ActivityStatus

# Create your views here.
def faqmain(request):
    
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
        faqs = Questions.objects.filter(question_type= 'FAQ')
        generals = Questions.objects.filter(question_type = 'General')
        return render(request, "faq/faqmain.html",{'faqs':faqs , 'generals':generals,'username':username,'is_buyer_logged_in':is_buyer_logged_in})
