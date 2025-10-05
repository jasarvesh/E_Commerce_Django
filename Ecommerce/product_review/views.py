from django.shortcuts import render,redirect
from login.models import ActivityStatus
from datetime import datetime, timedelta
from django.utils import timezone
from login.views import update_activity
from .models import *
from product.models import *
import base64
# Create your views here.

def review_for_product(request,prd_id):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        if request.method == 'POST':
            rating = request.POST.get('rating')
            review = request.POST.get('product_review')
            user_id = request.session.get('user_id')
            product_id = prd_id
            review_data = review_of_product(user_id=user_id, product_id=product_id, review=review, rating=rating)
            review_data.save()
            return redirect('product_detail',iddata=prd_id)
        else:
            update_activity(request)
            username = request.session.get('username')
            product_data = product.objects.get(product_id=prd_id)
            product_data.product_view_count = int(product_data.product_view_count) + 1
            product_data.save()
            product_size_price = product_stock_price_size.objects.filter(product_id = prd_id)
            initial_price_size = product_size_price[0]
            product_data.product_image1 = base64.b64encode(product_data.product_image1).decode('utf-8')

            if product_data.product_image2:
                product_data.product_image2 = base64.b64encode(product_data.product_image2).decode('utf-8')
            else:
                product_data.product_image2 = None

            if product_data.product_image3:
                product_data.product_image3 = base64.b64encode(product_data.product_image3).decode('utf-8')
            else:
                product_data.product_image3 = None
    
            if product_data.product_image4:
                product_data.product_image4 = base64.b64encode(product_data.product_image4).decode('utf-8')
            else:
                product_data.product_image4 = None
    
            if product_data.product_image5:
                product_data.product_image5 = base64.b64encode(product_data.product_image5).decode('utf-8')
            else:
                product_data.product_image5 = None

            if product_data.product_image6:
                product_data.product_image6 = base64.b64encode(product_data.product_image6).decode('utf-8')
            else:
                product_data.product_image6 = None

            if product_data.product_image7:
                product_data.product_image7 = base64.b64encode(product_data.product_image7).decode('utf-8')
            else:
                product_data.product_image7 = None

            if product_data.product_image8:
                product_data.product_image8 = base64.b64encode(product_data.product_image8).decode('utf-8')
            else:
                product_data.product_image8 = None
        
  
            product_data.product_colour = product_data.product_colour.split(',')
            context = {'product':product_data,'product_sps':product_size_price,'price_size':initial_price_size,'username':username}
            return render(request, 'product_review/review_for_product.html',context)