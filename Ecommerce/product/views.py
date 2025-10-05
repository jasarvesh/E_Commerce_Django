from django.shortcuts import HttpResponse, redirect, render
import rembg
from login.models import ActivityStatus
from .forms import *
from .models import *
from rembg import remove
from PIL import Image
from io import BytesIO
from django.core.files.uploadedfile import InMemoryUploadedFile
import onnxruntime
import base64
from django.contrib import messages
from urllib.parse import unquote
from datetime import datetime, timedelta
from django.shortcuts import get_object_or_404
from django.db import transaction
from django.db.models import Q
from django.db.models import Case, When, F, FloatField, Value
from django.core.paginator import Paginator
import logging
from django.utils import timezone
from groq import Groq
from login.views import update_activity

# Create your views here.
def index(request):
    messages.success(request, "Your action was successful!")
    messages.warning(request, "This is a warning message.")
    messages.error(request, "Something went wrong!")
    return redirect('view_product_seller')

def addproduct(request):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        update_activity(request)
        if request.method == 'POST':
            username = request.session.get('username')
            form = product_form(request.POST)
            if form.is_valid():
                image = request.FILES.get('product_image')
                rembg = request.POST.get('agreermbg')
                form = form.save(commit=False)
                form.product_name = form.product_name.capitalize()
                form.posted_by_id = request.session.get('user_id','TESTID1234')
                form.product_description = form.product_description.capitalize()
                form.product_material = form.product_material.capitalize()
                if rembg == 'on':
                    if image:
                        img = Image.open(image)

                        # Remove background
                        output = remove(img)

                        # Convert image to binary
                        img_io = BytesIO()
                        output.save(img_io, format='PNG')
                        binary_data = img_io.getvalue()
                        print(onnxruntime.get_device())  # Will print "GPU" if using GPU, otherwise "CPU"  
                        form.product_image1 = binary_data
                else:
                    form.product_image1 = image.read()
                form.product_view_count = 0
                form.product_average_review_rate = 0
                form.product_no_of_purchase = 0
                forms.product_no_of_returns = 0
                form.save()
                form.product_id = f'PRD{form.id}'  # Set product_id using the newly assigned id
                form.save(update_fields=['product_id'])  # Save only product_id field
                avail_size = request.POST.get('avail_size').split(',')
                for i in avail_size:
                    i = i.strip()
                    dataentry = product_stock_price_size(product_id = form.product_id , product_size = i , product_price = None , product_stock = None , product_discount_percentage = None , product_discount_price = None )
                    dataentry.save()

                if form.product_category == 'Customisable':
                    return redirect("customisable_product_form_1", iddata=form.product_id)
                else:
                    return redirect("product_description", iddata=form.product_id)
            else:
                context = {'form':form,'username':username}
                messages.warning(request, "Provide Proper values to the field")
                return render(request,'product/addproduct.html',context)
        else:
            username = request.session.get('username')
            form = product_form()
            context = {'form':form,'username':username}
            return render(request,'product/addproduct.html',context)

def size_price_entry_form(request,iddata):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        update_activity(request)
        username = request.session.get('username')
        entry = product_stock_price_size.objects.filter(product_id=iddata)
        if request.method == 'POST':
            for i in entry:
                price = int(request.POST.get(f'price{i.product_size}'))
                stock = int(request.POST.get(f'avail_stock{i.product_size}'))
                discount_percentage = int(request.POST.get(f'dis_per{i.product_size}'))
                discount_price = None
                if discount_percentage == 0:
                    discount_price = price - (price * discount_percentage / 100)
                else:
                    discount_price = price - (price * discount_percentage / 100)

                if price:
                    i.product_price = price
                if stock:
                    i.product_stock = stock
                if discount_percentage:
                    i.product_discount_percentage = discount_percentage
                if discount_price:
                    i.product_discount_price = discount_price
                i.save()
            messages.success(request, "product added successfully")
            return redirect('view_product_seller')
        else:
            entry = product_stock_price_size.objects.filter(product_id=iddata)
            context = {'product':entry,'username':username}
            messages.success(request, "product initially added , enter size , price and stock details to complete it")
            return render(request,'product/size_price_initial.html',context)

def size_price_entry_update(request,iddata):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        update_activity(request)
        username = request.session.get('username')
        entry = product_stock_price_size.objects.filter(product_id=iddata)
        if request.method == 'POST':
            for i in entry:
                price = int(request.POST.get(f'price{i.product_size}'))
                stock = int(request.POST.get(f'avail_stock{i.product_size}'))
                discount_percentage = int(request.POST.get(f'dis_per{i.product_size}'))
                print(discount_percentage)
                discount_price = None
                if discount_percentage == 0:
                    discount_price = price - (price * discount_percentage / 100)
                else:
                    discount_price = price - (price * discount_percentage / 100)

                if price:
                    i.product_price = price
                if stock:
                    i.product_stock = stock
                if discount_percentage:
                    if discount_percentage > 0:
                        i.product_discount_percentage = discount_percentage
                        print('1')
                    else:
                        i.product_discount_percentage = 0
                        print('2')
                if discount_price:
                    i.product_discount_price = discount_price
                i.save()
            messages.warning(request, "size price updated successfully")
            return redirect('view_product_seller')
        else:
            entry = product_stock_price_size.objects.filter(product_id=iddata)
            context = {'product':entry,'edit':True,'username':username}
            return render(request,'product/size_price_initial.html',context)


def viewproduct_seller(request):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        update_activity(request)
        username = request.session.get('username')
        product_list = product.objects.filter(posted_by_id=request.session.get('user_id','TESTID1234'))
        product_list_unique_id = product_list.values('product_id').distinct()
    
        if product_list:
            for i in product_list:
                if i.product_image1:
                    i.product_image1 = base64.b64encode(i.product_image1).decode('utf-8')
                else:
                    i.product_image1 = None

        product_size_price = product_stock_price_size.objects.all()
        unique_id = product_size_price.values('product_id').distinct()

        for i in product_list_unique_id:  # i is a dictionary
            i_product_id = i['product_id']
        
            for j in unique_id:  # j is also a dictionary
                if i_product_id == j['product_id']:
                    p = product_size_price.filter(product_id=i_product_id)
                    print(p)
                    for productentry in product_list:
                        if productentry.product_id == i_product_id:
                            price_data = p.values('product_price')
                            size_data = p.values('product_size')
                            discount_price = p.values('product_discount_price')
                            print(discount_price)
                            if discount_price: 
                                if len(price_data) > 1 and len(size_data) > 1:
                                    productentry.isoffer = True
                                    productentry.product_discount_price = f"{discount_price[0]['product_discount_price']}-{discount_price[len(discount_price)-1]['product_discount_price']}"
                                    productentry.product_price = f"{price_data[0]['product_price']}-{price_data[len(price_data)-1]['product_price']}"
                                    productentry.product_avail_size = f"{size_data[0]['product_size']}-{size_data[len(size_data)-1]['product_size']}"
                                else:
                                    productentry.isoffer = True
                                    productentry.product_discount_price = discount_price[0]['product_discount_price']
                                    productentry.product_price = price_data[0]['product_price']
                                    productentry.product_avail_size = size_data[0]['product_size']
                            else:
                                if len(price_data) > 1 and len(size_data) > 1:
                                    productentry.product_price = f"{price_data[0]['product_price']}-{price_data[len(price_data)-1]['product_price']}"
                                    productentry.product_avail_size = f"{size_data[0]['product_size']}-{size_data[len(size_data)-1]['product_size']}"
                                else:
                                    productentry.product_price = price_data[0]['product_price']
                                    productentry.product_avail_size = size_data[0]['product_size']
                            print(productentry.product_price)

        count = len(product_list) if product_list else 0
    
        context = {'product': product_list, 'count': count,'username':username}
        return render(request, 'product/viewproduct_seller.html', context)

def add_images(request,iddata):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        update_activity(request)
        username = request.session.get('username')
        data = product.objects.get(product_id=iddata)
        if request.method == 'POST':
            binary_data2 = data.product_image2
            binary_data3 = data.product_image3
            binary_data4 = data.product_image4
            binary_data5 = data.product_image5
            binary_data6 = data.product_image6
            binary_data7 = data.product_image7
            binary_data8 = data.product_image8
      
            image2 = request.FILES.get('product_image2')
            image3 = request.FILES.get('product_image3')
            image4 = request.FILES.get('product_image4')
            image5 = request.FILES.get('product_image5')    
            image6 = request.FILES.get('product_image6')
            image7 = request.FILES.get('product_image7')
            image8 = request.FILES.get('product_image8')
       
            rembg2 = request.POST.get('rembg2')
            rembg3 = request.POST.get('rembg3')
            rembg4 = request.POST.get('rembg4')
            rembg5 = request.POST.get('rembg5')
            rembg6 = request.POST.get('rembg6')
            rembg7 = request.POST.get('rembg7')
            rembg8 = request.POST.get('rembg8')
        
            if rembg2 == 'on':
                    if image2:
                        img = Image.open(image2)

                        # Remove background
                        output = remove(img)

                        # Convert image to binary
                        img_io = BytesIO()
                        output.save(img_io, format='PNG')
                        binary_data2 = img_io.getvalue()
                        print(onnxruntime.get_device())  # Will print "GPU" if using GPU, otherwise "CPU"  
               
                    
            else:
                    if image2:
                        binary_data2 = image2.read()
                

            if rembg3 == 'on':
                    if image3:
                        img = Image.open(image3)

                        # Remove background
                        output = remove(img)

                        # Convert image to binary
                        img_io = BytesIO()
                        output.save(img_io, format='PNG')
                        binary_data3 = img_io.getvalue()
                        print(onnxruntime.get_device())  # Will print "GPU" if using GPU, otherwise "CPU"  
                
                    
            else:
                    if image3:
                        binary_data3 = image3.read()
                

            if rembg4 == 'on':
                if image4:
                    img = Image.open(image4)

                    # Remove background
                    output = remove(img)

                    # Convert image to binary
                    img_io = BytesIO()
                    output.save(img_io, format='PNG')
                    binary_data4 = img_io.getvalue()
                    print(onnxruntime.get_device())  # Will print "GPU" if using GPU, otherwise "CPU"  
            
            
            else:
                if image4:
                    binary_data4 = image4.read()
            

            if rembg5 == 'on':
                if image5:
                    img = Image.open(image5)

                    # Remove background
                    output = remove(img)

                    # Convert image to binary
                    img_io = BytesIO()
                    output.save(img_io, format='PNG')
                    binary_data5 = img_io.getvalue()
                    print(onnxruntime.get_device())  # Will print "GPU" if using GPU, otherwise "CPU"  
            
            
            else:
                if image5:
                    binary_data5 = image5.read()
            
        
            if rembg6 == 'on':
                if image6:
                    img = Image.open(image6)

                    # Remove background
                    output = remove(img)

                    # Convert image to binary
                    img_io = BytesIO()
                    output.save(img_io, format='PNG')
                    binary_data6 = img_io.getvalue()
                    print(onnxruntime.get_device())  # Will print "GPU" if using GPU, otherwise "CPU"  
            
            
            else:
                if image6:
                    binary_data6 = image6.read()
            

            if rembg7 == 'on':
                if image7:
                    img = Image.open(image7)

                    # Remove background
                    output = remove(img)

                    # Convert image to binary
                    img_io = BytesIO()
                    output.save(img_io, format='PNG')
                    binary_data7 = img_io.getvalue()
                    print(onnxruntime.get_device())  # Will print "GPU" if using GPU, otherwise "CPU"  
            
            
            else:
                if image7:
                    binary_data7 = image7.read()
            
            if rembg8 == 'on':
                if image8:
                    img = Image.open(image8)

                    # Remove background
                    output = remove(img)

                    # Convert image to binary
                    img_io = BytesIO()
                    output.save(img_io, format='PNG')
                    binary_data8 = img_io.getvalue()
                    print(onnxruntime.get_device())  # Will print "GPU" if using GPU, otherwise "CPU"  
           
            
            else:
                if image8:
                    binary_data8 = image8.read()
           

       

            data.product_image2 = binary_data2
            data.product_image3 = binary_data3
            data.product_image4 = binary_data4
            data.product_image5 = binary_data5
            data.product_image6 = binary_data6
            data.product_image7 = binary_data7
            data.product_image8 = binary_data8
       
            data.save()
            messages.success(request, "Product added successfully")
            return redirect('view_product_seller')
        else:
            context = {'product':data,'username':username}
            return render(request,'product/addimages.html',context)





def edit_product(request,iddata):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        update_activity(request)
        data = product.objects.get(product_id=iddata)
        product_image = data.product_image1
        username = request.session.get('username')
        if request.method == 'POST':
            form = product_form(request.POST,instance=data)
            if form.is_valid():
                image = request.FILES.get('product_image')
                rembg = request.POST.get('agreermbg')
                form = form.save(commit=False)
                binary_data = product_image
                if rembg == 'on':
                    if image:
                        img = Image.open(image)
                        # Remove background
                        output = remove(img)
                        # Convert image to binary
                        img_io = BytesIO()
                        output.save(img_io, format='PNG')
                        binary_data = img_io.getvalue()
                        print(onnxruntime.get_device())
                else:
                    if image:
                        binary_data = image.read()
                data.product_name = form.product_name
                data.product_description = form.product_description
                data.product_material = form.product_material
                data.product_net_quantity = form.product_net_quantity
                data.product_colour = form.product_colour
                data.product_category = form.product_category
                data.product_type = form.product_type
                data.product_breadth = form.product_breadth
                data.product_length = form.product_length
                data.product_height = form.product_height
                data.product_weight = form.product_weight
                data.product_country_of_origin = form.product_country_of_origin
                data.product_manufacturer_info = form.product_manufacturer_info
                data.product_importer_info = form.product_importer_info
                data.product_packer_info = form.product_packer_info
             
                data.product_image1 = binary_data

                data.save()
                messages.success(request, "Product Editted Successfully")
                return redirect("view_product_seller")
            else:
                context = {'form':form,'username':username}
                messages.warning(request, "Provide Proper values to the field")
                return render(request,'product/addproduct.html',context)
        else:
                form = product_form(instance=data)
                context = {'form':form,'edit':True,'username':username}
                return render(request,'product/addproduct.html',context)

def product_detail(request,iddata):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        update_activity(request)
        username = request.session.get('username')
        product_data = product.objects.get(product_id=iddata)
        product_data.product_view_count = int(product_data.product_view_count) + 1
        product_data.save()
        product_size_price = product_stock_price_size.objects.filter(product_id = iddata)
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
        return render(request,'product/product_detail.html',context)

def product_detail_size(request,iddata,size):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        update_activity(request)
        username = request.session.get('username')
        print('data: ',iddata)
        product_data = product.objects.get(product_id=iddata)
        product_size_price = product_stock_price_size.objects.filter(product_id = iddata)

        for entry in product_size_price:
            if entry.product_size == size:
                initial_price_size = entry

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
        return render(request,'product/product_detail.html',context)

def product_wishlist_entry(request,prod_id,size_id):
    username = request.session.get('username')
    user_id_data = request.session.get('user_id','TESTID1234')
    if user_id_data[:3] == 'SEL':
        messages.warning(request, "Seller cannot add product to wishlist")
        previous_url = request.META.get('HTTP_REFERER', '/')
        return redirect(previous_url)
    if not user_id_data:
        messages.warning(request, "Please login to add product to cart")
        previous_url = request.META.get('HTTP_REFERER', '/')
        return redirect(previous_url)
    if product_wishlist.objects.filter(product_id=prod_id,sps_id = size_id,user_id=request.session.get('user_id','TESTID1234')).exists():
        messages.warning(request, "This product is already added in wishlist")
        return redirect('product_detail',iddata = prod_id)
    else:
        wishentry = product_wishlist(product_id=prod_id,sps_id = size_id,user_id=request.session.get('user_id','TESTID1234'))
        wishentry.save()
        messages.success(request, "Added to wishlist")
        return redirect('product_detail',iddata = prod_id)

def product_wishlist_display(request):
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
        user_id_data = request.session.get('user_id','TESTID1234')
        if user_id_data[:3] == 'SEL':
            messages.warning(request, "Seller cannot access this feature")
            previous_url = request.META.get('HTTP_REFERER', '/')
            return redirect(previous_url)
        if not user_id_data:
            messages.warning(request, "Please login to add product to cart")
            previous_url = request.META.get('HTTP_REFERER', '/')
            return redirect(previous_url)
        product_data = product_wishlist.objects.filter(user_id=request.session.get('user_id','TESTID1234'))
        count = 0
        if product_data:
            for entry in product_data:
                actual_entry = product.objects.get(product_id=entry.product_id)
                entry.product_name = actual_entry.product_name
                entry.product_image1 = base64.b64encode(actual_entry.product_image1).decode('utf-8')
                entry.product_category = actual_entry.product_category
                sps = product_stock_price_size.objects.get(product_id = entry.product_id , id=entry.sps_id)
                entry.product_price = sps.product_price
                entry.product_stock = sps.product_stock
                entry.product_size = sps.product_size
                entry.product_discount_percentage = sps.product_discount_percentage
                entry.product_discount_price = sps.product_discount_price

            count = len(product_data)
        context = {'product':product_data,'count':count,'username':username,'is_buyer_logged_in':is_buyer_logged_in}
        return render(request,'product/product_wishlist.html',context)
    
        
def add_to_cart(request,prod_id,size_id,colour,quantity):
    username = request.session.get('username')
    user_id_data = request.session.get('user_id','TESTID1234')
    if user_id_data[:3] == 'SEL':
        messages.warning(request, "Seller cannot access the cart")
        previous_url = request.META.get('HTTP_REFERER', '/')
        return redirect(previous_url)
    if not user_id_data:
        messages.warning(request, "Please login to add product to cart")
        previous_url = request.META.get('HTTP_REFERER', '/')
        return redirect(previous_url)
    colour = unquote(colour)
    cart_data = cart.objects.get(user_id=request.session.get('user_id','TESTID1234'))
    cart_id = cart_data.cart_id
    product_price = product_stock_price_size.objects.get(id=size_id)
    product_data = product.objects.get(product_id=prod_id)
    if product_price.product_stock == 0:
        messages.warning(request, "Product is out of stock")
        return redirect('product_detail',iddata = prod_id)
    if product_price.product_stock < int(quantity):
        messages.warning(request, "Product is not available in this quantity")
        return redirect('product_detail',iddata = prod_id)

    if product_price.product_discount_percentage == 0:
        cart_data.total_price = int(cart_data.total_price) + (int(quantity)*product_price.product_price)
    else:
        cart_data.total_price = int(cart_data.total_price) + (int(quantity)*product_price.product_discount_price)
    print(cart_data.total_price)
    cart_product_entry = cart_item(cart_id=cart_id,product_id=prod_id,sps_id=size_id,colour = colour , quantity = int(quantity) , user_id=request.session.get('user_id','TESTID1234'),converted_to_order=False)
    cart_product_entry.save()
    cart_data.save()
    messages.success(request, "Product added to cart")
    return redirect('product_detail',iddata = prod_id)

def view_cart(request):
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
        user_id_data = request.session.get('user_id',None)
        if not user_id_data:
            messages.warning(request, "Please login to view cart")
            previous_url = request.META.get('HTTP_REFERER', '/')
            return redirect(previous_url)
        if user_id_data[:3] == 'SEL':
            messages.warning(request, "Seller cannot access the cart")
            previous_url = request.META.get('HTTP_REFERER', '/')
            return redirect(previous_url)
        print(user_id_data)
        if not user_id_data:
            messages.warning(request, "Please login to add product to cart")
            previous_url = request.META.get('HTTP_REFERER', '/')
            return redirect(previous_url)
        cart_data = cart.objects.get(user_id=request.session.get('user_id','TESTID1234'))
        cart_items = cart_item.objects.filter(cart_id=cart_data.cart_id,converted_to_order = False)
        count = 0
        if cart_items:
            for entry in cart_items:
                actual_entry = product.objects.get(product_id=entry.product_id)
                entry.product_name = actual_entry.product_name
                entry.product_image1 = base64.b64encode(actual_entry.product_image1).decode('utf-8')
                entry.product_category = actual_entry.product_category
                sps = product_stock_price_size.objects.get(product_id = entry.product_id , id=entry.sps_id)
                entry.product_price = sps.product_price
                entry.product_stock = sps.product_stock
                entry.product_size = sps.product_size
                entry.product_discount_percentage = sps.product_discount_percentage
                entry.product_discount_price =sps.product_discount_price
                if entry.product_discount_percentage == 0:
                    entry.product_final_price = int(sps.product_price)*int(entry.quantity)
                else:
                    entry.product_final_price = int(sps.product_discount_price)*int(entry.quantity)
            count = len(cart_items)
        context = {'product':cart_items,'count':count,'price':cart_data,'cart_id':cart_data.cart_id,'username':username,'is_buyer_logged_in ':is_buyer_logged_in }
        return render(request,'product/cart.html',context)

def remove_cart_item(request,iddata):
    username = request.session.get('username')
    cart_data = cart.objects.get(user_id=request.session.get('user_id','TESTID1234'))
    cart_item_data = cart_item.objects.get(id=iddata,converted_to_order = False)
    product_price_data = product_stock_price_size.objects.get(id = cart_item_data.sps_id)
    product_price_value = 0
    if product_price_data.product_discount_percentage > 0 :
        product_price_value = int(cart_item_data.quantity)*int(product_price_data.product_discount_price)
    else:
        product_price_value = int(cart_item_data.quantity)*int(product_price_data.product_price)
    cart_data.total_price = int(cart_data.total_price) - product_price_value
    cart_data.save()
    cart_item_data.delete()
    messages.success(request, "Product removed from cart")
    return redirect('cart_display')

@transaction.atomic
def buy_product(request,iddata):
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
            user_id = request.session.get('user_id', 'TESTID1234')
            cart_data = get_object_or_404(cart, user_id=user_id)
            cart_item_data = cart_item.objects.filter(cart_id=iddata, converted_to_order=False)
            form = buy_cart_form(request.POST)
            if form.is_valid():
                if not cust_address.objects.filter(user_id=user_id,receiver_name=form.cleaned_data['receiver_name'],receiver_number =form.cleaned_data['receiver_number'],receiver_email = form.cleaned_data['receiver_email'],add_line1=form.cleaned_data['add_line1'],city = form.cleaned_data['city'],state = form.cleaned_data['state'],country = form.cleaned_data['country'],pincode = form.cleaned_data['pincode'],landmark = form.cleaned_data['landmark'] ).exists():
                    new_add = cust_address(user_id=user_id,receiver_name=form.cleaned_data['receiver_name'],receiver_number =form.cleaned_data['receiver_number'],receiver_email = form.cleaned_data['receiver_email'],add_line1=form.cleaned_data['add_line1'],city = form.cleaned_data['city'],state = form.cleaned_data['state'],country = form.cleaned_data['country'],pincode = form.cleaned_data['pincode'],landmark = form.cleaned_data['landmark'])
                    new_add.save()
                pay_method = form.cleaned_data['payment_mode']
                errors_found = False

                for entry in cart_item_data:
                    stock_data = product_stock_price_size.objects.get(id=entry.sps_id)
                    if stock_data.product_stock < entry.quantity:
                        product_name = product.objects.get(product_id=entry.product_id).product_name
                        messages.warning(request, f'The Product {product_name} is not available in this quantity.')
                        return redirect('cart_display')

                # All checks passed, process order
                for entry in cart_item_data:
                    stock_data = product_stock_price_size.objects.get(id=entry.sps_id)
                    product_data = product.objects.get(product_id=entry.product_id)

                    # Create new order instance
                    order = form.save(commit=False)
                    order.user_id = user_id
                    order.expected_delivery = datetime.today() + timedelta(days=14)
                    order.order_status = 'Order Placed'
                    order.payment_status = 'Pending'
                    order.product_id = entry.product_id
                    product_data = product.objects.get(product_id=entry.product_id)
                    product_data.product_no_of_purchase += 1
                    product_data.save()
                    order.sps_id = entry.sps_id
                    order.seller_id = product_data.posted_by_id
                    order.colour = entry.colour
                    order.quantity = entry.quantity

                    if stock_data.product_discount_percentage > 0:
                        order_price = int(entry.quantity) * int(stock_data.product_discount_price)
                    else:
                        order_price = int(entry.quantity) * int(stock_data.product_price)
                    order.order_price = order_price
                    cart_data.total_price -= order_price
                    order.save()
                    order.order_id = f'ORD{order.id}'
                    order.save(update_fields=['order_id'])

                    entry.converted_to_order = True
                    entry.save()

                    if pay_method == 'Cash on Delivery':
                        stock_data.product_stock -= entry.quantity
                        stock_data.save()

                cart_data.save()

                if pay_method == 'Cash on Delivery':
                    return redirect('success')
                else:
                    return HttpResponse(f'Payment Gateway: total amount {cart_data.total_price}')
            else:
                messages.error(request, form.errors)
                return redirect('buy_cart', iddata=iddata)


        else:
            address_data = cust_address.objects.filter(user_id=request.session.get('user_id','TESTID1234'))
            cart_data = cart.objects.get(user_id=request.session.get('user_id','TESTID1234'))
            cart_item_data = cart_item.objects.filter(cart_id=iddata,converted_to_order = False)
            count = 0
            form = buy_cart_form()
            if cart_item_data:
                for entry in cart_item_data:
                    actual_entry = product.objects.get(product_id=entry.product_id)
                    entry.product_name = actual_entry.product_name
                    entry.product_image1 = base64.b64encode(actual_entry.product_image1).decode('utf-8')
                    entry.product_category = actual_entry.product_category
                    sps = product_stock_price_size.objects.get(product_id = entry.product_id , id=entry.sps_id)
                    entry.product_price = sps.product_price
                    entry.product_stock = sps.product_stock
                    if entry.product_stock == 0:
                        messages.warning(request, "Product is out of stock")
                        return redirect('cart_display')
                    entry.product_size = sps.product_size
                    entry.product_discount_percentage = sps.product_discount_percentage
                    entry.product_discount_price =sps.product_discount_price
                    if entry.product_discount_percentage == 0:
                        entry.product_final_price = int(sps.product_price)*int(entry.quantity)
                    else:
                        entry.product_final_price = int(sps.product_discount_price)*int(entry.quantity)
                count = len(cart_item_data)
            print(count)
            context = {'product':cart_item_data,'count':count,'price':cart_data,'form':form,'address':address_data,'username':username,'is_buyer_logged_in':is_buyer_logged_in}
            return render(request,'product/buy.html',context)
  
def success_payment(request):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        update_activity(request)
        username = request.session.get('username')
        is_buyer_logged_in = None
        if user_id:
            is_buyer_logged_in = user_id[:3] == 'BUY'
        context = {'username':username,'is_buyer_logged_in':is_buyer_logged_in}
        return render(request,'product/success.html',context)


def order_history(request):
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
        order_data = order.objects.filter(user_id=request.session.get('user_id','TESTID1234'))
        count = 0
        if order_data:
            for entry in order_data:
                actual_entry = product.objects.get(product_id=entry.product_id)
                entry.product_name = actual_entry.product_name
                entry.product_image1 = base64.b64encode(actual_entry.product_image1).decode('utf-8')
                entry.product_category = actual_entry.product_category
                sps = product_stock_price_size.objects.get(product_id = entry.product_id , id=entry.sps_id)
                entry.product_price = sps.product_price
                entry.product_stock = sps.product_stock
                entry.product_size = sps.product_size
                entry.product_discount_percentage = sps.product_discount_percentage
                entry.product_discount_price = sps.product_discount_price
                if entry.product_discount_percentage == 0:
                    entry.product_final_price = int(sps.product_price)*int(entry.quantity)
                else:
                    entry.product_final_price = int(sps.product_discount_price)*int(entry.quantity)
            count = len(order_data)
        context = {'product':order_data,'count':count,'username':username,'is_buyer_logged_in':is_buyer_logged_in}
        return render(request,'product/orders_consumer.html',context)

def order_details(request,iddata):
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
        order_data  = order.objects.get(id = iddata)
        product_data = product.objects.get(product_id=order_data.product_id)
        order_data.product_name = product_data.product_name
        order_data.product_image1 = base64.b64encode(product_data.product_image1).decode('utf-8')
        order_data.product_category = product_data.product_category
        sps = product_stock_price_size.objects.get(product_id = order_data.product_id , id=order_data.sps_id)
        order_data.product_discount_percentage = sps.product_discount_percentage
        if sps.product_discount_percentage == 0:
            order_data.product_final_price = int(sps.product_price)*int(order_data.quantity)
        else:
            order_data.product_final_price = int(sps.product_discount_price)*int(order_data.quantity)
        context = {'product':order_data,'username':username,'is_buyer_logged_in':is_buyer_logged_in}
        return render(request,'product/order_details.html',context)

def cancel_order(request,iddata):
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
            reason = request.POST.get('cancel_reason')
            order_data = order.objects.get(id = iddata)
            order_data.order_status = 'Cancelled'
            if order_data.payment_mode == 'Cash on Delivery':
                order_data.payment_status = 'Refund Not Applicable'
            else:
                order_data.payment_status = 'Refund Initiated'
            order_data.reason_for_return = reason
            order_data.save()
            product_data = product_stock_price_size.objects.get(id=order_data.sps_id)
            product_data.product_stock += order_data.quantity
            product_data.save()
            messages.success(request, "Order Cancelled Successfully")
            return redirect('order_history')
        else:
            order_data = order.objects.get(id = iddata)
            product_data = product.objects.get(product_id=order_data.product_id)
            order_data.product_name = product_data.product_name
            order_data.product_image1 = base64.b64encode(product_data.product_image1).decode('utf-8')
            order_data.product_category = product_data.product_category
            sps = product_stock_price_size.objects.get(product_id = order_data.product_id , id=order_data.sps_id)
            order_data.product_discount_percentage = sps.product_discount_percentage
            if sps.product_discount_percentage == 0:
                order_data.product_final_price = int(sps.product_price)*int(order_data.quantity)
            else:
                order_data.product_final_price = int(sps.product_discount_price)*int(order_data.quantity)
            context = {'product':order_data,'username':username,'is_buyer_logged_in':is_buyer_logged_in}
            return render(request,'product/cancel_order.html',context)


def return_order(request,iddata):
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
            reason = request.POST.get('return_reason')
            order_data = order.objects.get(id = iddata)
            order_data.order_status = 'return initiated'
            order_data.payment_status = 'Money to be collected from customer'
            order_data.reason_for_return = reason
            order_data.save()
            product_data = product_stock_price_size.objects.get(id=order_data.sps_id)
            product_data.product_stock += order_data.quantity
            product_data.save()
            messages.success(request, "Return Request is submitted Successfully")
            return redirect('order_history')
        else:
            order_data = order.objects.get(id = iddata)
            product_data = product.objects.get(product_id=order_data.product_id)
            order_data.product_name = product_data.product_name
            order_data.product_image1 = base64.b64encode(product_data.product_image1).decode('utf-8')
            order_data.product_category = product_data.product_category
            sps = product_stock_price_size.objects.get(product_id = order_data.product_id , id=order_data.sps_id)
            order_data.product_discount_percentage = sps.product_discount_percentage
            if sps.product_discount_percentage == 0:
                order_data.product_final_price = int(sps.product_price)*int(order_data.quantity)
            else:
                order_data.product_final_price = int(sps.product_discount_price)*int(order_data.quantity)
            context = {'product':order_data,'return':True,'username':username,'is_buyer_logged_in':is_buyer_logged_in}
            return render(request,'product/cancel_order.html',context)

def add_address(request):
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
            form = add_address_form(request.POST)
            if form.is_valid():
                form = form.save(commit=False)
                form.user_id = request.session.get('user_id','TESTID1234')
                form.save()
                messages.success(request, "Address added successfully")
                return redirect('address_display')
            else:
                context = {'form':form}
                messages.warning(request, "Provide Proper values to the field")
                return render(request,'product/add_address.html',context)
        else:
            form = add_address_form()
            context = {'form':form,'username':username,'is_buyer_logged_in':is_buyer_logged_in}
            return render(request,'product/add_address.html',context)

def new_size(request,iddata):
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
        product_id = iddata
        if request.method == 'POST':
            size= request.POST.get('size')
            price = request.POST.get('price')
            stock = request.POST.get('stock')
            discount_percentage = request.POST.get('dis_per')

            if discount_percentage==0:
                discount_price = int(price) - (int(price) * int(discount_percentage) / 100)
            else:
                discount_price = int(price) - (int(price) * int(discount_percentage) / 100)

            entry = product_stock_price_size(product_id = product_id , product_size = size , product_price = price , product_stock = stock , product_discount_percentage = discount_percentage , product_discount_price = discount_price )
            entry.save()
            messages.success(request, "Size added successfully")
            return redirect('view_product_seller')
        
        else:
            context = {'product_id':product_id,'username':username,'is_buyer_logged_in':is_buyer_logged_in}
            return render(request,'product/add_new_size.html',context)

def homepage(request):
    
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
        if user_id and user_id[:3] == 'SEL':
            return redirect('view_product_seller')
        else:
            username = request.session.get('username')
            category = category_of_product.objects.all()    
            trending_product = product.objects.filter().order_by('product_view_count')
            if len(trending_product) >= 12 :
                trending_product = trending_product[:12]
            trending_product = trending_product.reverse()
            print(trending_product)
            for entry in trending_product:
                entry.product_image1 = base64.b64encode(entry.product_image1).decode('utf-8')
                price_data = product_stock_price_size.objects.filter(product_id = entry.product_id)
                start_size =  price_data[0]
                end_size = price_data[len(price_data)-1]
                entry.product_size = f"{start_size.product_size}-{end_size.product_size}"
                if start_size == end_size:
                    entry.product_size = start_size.product_size
                price_data = price_data[0] 
                if price_data.product_discount_percentage == 0:
                    entry.product_price = price_data.product_price
                else:
                    entry.product_price = price_data.product_discount_price
                    entry.old_price = price_data.product_price
                entry.size_id = price_data.id
                entry.product_discount_percentage = price_data.product_discount_percentage
            # Special Product
            special_product = product.objects.filter().order_by('product_average_review_rate')
            if len(special_product) >= 10 :
                special_product = special_product[:10]
            special_product = special_product.reverse()
            print(special_product)
            for entry in special_product:
                entry.product_image1 = base64.b64encode(entry.product_image1).decode('utf-8')
                price_data = product_stock_price_size.objects.filter(product_id = entry.product_id)
                start_size =  price_data[0]
                end_size = price_data[len(price_data)-1]
                entry.product_size = f"{start_size.product_size}-{end_size.product_size}"
                if start_size == end_size:
                    entry.product_size = start_size.product_size
                price_data = price_data[0] 
                if price_data.product_discount_percentage == 0:
                    entry.product_price = price_data.product_price
                else:
                    entry.product_price = price_data.product_discount_price
                    entry.old_price = price_data.product_price
                entry.size_id = price_data.id
                entry.product_discount_percentage = price_data.product_discount_percentage
            #customer choice products
            customer_product = product.objects.filter().order_by('product_no_of_purchase')
            if len(special_product) >= 10 :
                customer_product = customer_product[:10]
            customer_product = customer_product.reverse()
            print(customer_product)
            for entry in customer_product:
                entry.product_image1 = base64.b64encode(entry.product_image1).decode('utf-8')
                price_data = product_stock_price_size.objects.filter(product_id = entry.product_id)
                start_size =  price_data[0]
                end_size = price_data[len(price_data)-1]
                entry.product_size = f"{start_size.product_size}-{end_size.product_size}"
                if start_size == end_size:
                    entry.product_size = start_size.product_size
                price_data = price_data[0] 
                if price_data.product_discount_percentage == 0:
                    entry.product_price = price_data.product_price
                else:
                    entry.product_price = price_data.product_discount_price
                    entry.old_price = price_data.product_price
                entry.size_id = price_data.id
                entry.product_discount_percentage = price_data.product_discount_percentage
            context = {'category':category,'trending_product':trending_product,'special_product':special_product,'customer_product':customer_product,'username':username,'is_buyer_logged_in':is_buyer_logged_in}
            return render(request,'product/index.html',context)

def search_product(request, keyword):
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
        keyword = unquote(keyword)
    
        filters = request.POST if request.method == "POST" else request.GET
        category = filters.get('category')
        size = filters.get('size')
        min_price = filters.get('min_price')
        max_price = filters.get('max_price')
        rating = filters.get('rating')

        products = product.objects.all()

        if keyword:
            products = products.filter(
                Q(product_name__icontains=keyword) | Q(product_description__icontains=keyword)
            )

        if category:
            products = products.filter(product_category__iexact=category)

        if rating:
            products = products.filter(product_average_review_rate__gte=float(rating))

        stock_filter = product_stock_price_size.objects.annotate(
            effective_price=Case(
                When(product_discount_percentage=0, then=F('product_price')),
                default=F('product_discount_price'),
                output_field=FloatField()
            )
        )

        if size:
            stock_filter = stock_filter.filter(product_size__iexact=size)

        if min_price:
            stock_filter = stock_filter.filter(effective_price__gte=float(min_price))

        if max_price:
            stock_filter = stock_filter.filter(effective_price__lte=float(max_price))

        matched_ids = stock_filter.values_list('product_id', flat=True).distinct()
        products = products.filter(product_id__in=matched_ids)
        products = products.order_by('-product_no_of_purchase', '-product_average_review_rate')

        # Pagination
        paginator = Paginator(products, 9)  # Show 9 products per page
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        # Annotate product with details
        for entry in page_obj:
            try:
                entry.product_image1 = base64.b64encode(entry.product_image1).decode('utf-8')
            except:
                entry.product_image1 = ""

            price_data_list = product_stock_price_size.objects.filter(product_id=entry.product_id)
            if price_data_list.exists():
                start_size = price_data_list[0]
                end_size = price_data_list[len(price_data_list) - 1]
                entry.product_size = f"{start_size.product_size}-{end_size.product_size}" if start_size.product_size != end_size.product_size else start_size.product_size
                price_data = price_data_list[0]

                if price_data.product_discount_percentage == 0:
                    entry.product_price = price_data.product_price
                else:
                    entry.product_price = price_data.product_discount_price
                    entry.old_price = price_data.product_price

                entry.size_id = price_data.id
                entry.product_discount_percentage = price_data.product_discount_percentage

        category_data = category_of_product.objects.all()
        return render(request, 'product/searchresult.html', {
            'product': page_obj,
            'category': category_data,
            'page_obj': page_obj,
            'username':username,
            'is_buyer_logged_in':is_buyer_logged_in
        })

@transaction.atomic
def buy_single_product(request, prod_id, size_id, colour, quantity):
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
            user_id = request.session.get('user_id', 'TESTID1234')
            form = buy_cart_form(request.POST)

            if form.is_valid():
                if not cust_address.objects.filter(
                    user_id=user_id,
                    receiver_name=form.cleaned_data['receiver_name'],
                    receiver_number=form.cleaned_data['receiver_number'],
                    receiver_email=form.cleaned_data['receiver_email'],
                    add_line1=form.cleaned_data['add_line1'],
                    city=form.cleaned_data['city'],
                    state=form.cleaned_data['state'],
                    country=form.cleaned_data['country'],
                    pincode=form.cleaned_data['pincode'],
                    landmark=form.cleaned_data['landmark']
                ).exists():
                    new_add = cust_address(
                        user_id=user_id,
                        receiver_name=form.cleaned_data['receiver_name'],
                        receiver_number=form.cleaned_data['receiver_number'],
                        receiver_email=form.cleaned_data['receiver_email'],
                        add_line1=form.cleaned_data['add_line1'],
                        city=form.cleaned_data['city'],
                        state=form.cleaned_data['state'],
                        country=form.cleaned_data['country'],
                        pincode=form.cleaned_data['pincode'],
                        landmark=form.cleaned_data['landmark']
                    )
                    new_add.save()

                pay_method = form.cleaned_data['payment_mode']
                stock_data = get_object_or_404(product_stock_price_size, id=size_id)
                product_data = get_object_or_404(product, product_id=prod_id)

                if stock_data.product_stock < int(quantity):
                    messages.warning(request, f'The Product {product_data.product_name} is not available in this quantity.')
                    return redirect('product_detail', prod_id)

                # Create the order
                order_obj = form.save(commit=False)
                order_obj.user_id = user_id
                order_obj.expected_delivery = datetime.today() + timedelta(days=14)
                order_obj.order_status = 'Order Placed'
                order_obj.payment_status = 'Pending'
                order_obj.product_id = prod_id
                order_obj.sps_id = size_id
                order_obj.seller_id = product_data.posted_by_id
                order_obj.colour = colour
                order_obj.quantity = quantity

                if stock_data.product_discount_percentage > 0:
                    order_price = int(quantity) * int(stock_data.product_discount_price)
                else:
                    order_price = int(quantity) * int(stock_data.product_price)

                order_obj.order_price = order_price
                order_obj.save()
                order_obj.order_id = f'ORD{order_obj.id}'
                order_obj.save(update_fields=['order_id'])

                product_data.product_no_of_purchase += 1
                product_data.save()

                if pay_method == 'Cash on Delivery':
                    stock_data.product_stock -= int(quantity)
                    stock_data.save()

                if pay_method == 'Cash on Delivery':
                    return redirect('success')
                else:
                    return HttpResponse(f'Payment Gateway: total amount {order_price}')
            else:
                messages.error(request, form.errors)
                return redirect('product_detail', prod_id)

        else:
            user_id_data = request.session.get('user_id','TESTID1234')
            if user_id_data[:3] == 'SEL':
                messages.warning(request, "Seller cannot buy product")
                previous_url = request.META.get('HTTP_REFERER', '/')
                return redirect(previous_url)
            if not user_id_data:
                messages.warning(request, "Please login to add product to cart")
                previous_url = request.META.get('HTTP_REFERER', '/')
                return redirect(previous_url)
            product_data = get_object_or_404(product, product_id=prod_id)
            sps = get_object_or_404(product_stock_price_size, id=size_id)
            address_data = cust_address.objects.filter(user_id=request.session.get('user_id','TESTID1234'))

            product_data.product_image1 = base64.b64encode(product_data.product_image1).decode('utf-8')
            product_data.product_price = sps.product_price
            product_data.product_stock = sps.product_stock
            product_data.product_size = sps.product_size
            product_data.product_discount_percentage = sps.product_discount_percentage
            product_data.product_discount_price = sps.product_discount_price

            if sps.product_discount_percentage == 0:
                product_data.product_final_price = int(sps.product_price) * int(quantity)
            else:
                product_data.product_final_price = int(sps.product_discount_price) * int(quantity)

            form = buy_cart_form()
            context = {
                'product': [product_data],
                'count': 1,
                'price': {'total_price': product_data.product_final_price},
                'form': form,
                'address': address_data,
                'quantity': quantity,
                'colour': colour,
                'username':username,
                'is_buyer_logged_in':is_buyer_logged_in
            }
            return render(request, 'product/buy.html', context)

def order_history_seller(request):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        update_activity(request)
        username = request.session.get('username')
        order_data = order.objects.filter(seller_id=request.session.get('user_id','TESTID1234'))
        count = 0
        if order_data:
            for entry in order_data:
                actual_entry = product.objects.get(product_id=entry.product_id)
                entry.product_name = actual_entry.product_name
                entry.product_image1 = base64.b64encode(actual_entry.product_image1).decode('utf-8')
                entry.product_category = actual_entry.product_category
                sps = product_stock_price_size.objects.get(product_id = entry.product_id , id=entry.sps_id)
                entry.product_price = sps.product_price
                entry.product_stock = sps.product_stock
                entry.product_size = sps.product_size
                entry.product_discount_percentage = sps.product_discount_percentage
                entry.product_discount_price = sps.product_discount_price
                if entry.product_discount_percentage == 0:
                    entry.product_final_price = int(sps.product_price)*int(entry.quantity)
                else:
                    entry.product_final_price = int(sps.product_discount_price)*int(entry.quantity)
            count = len(order_data)
        context = {'product':order_data,'count':count,'username':username}
        return render(request,'product/orders_seller_record.html',context)




from .models import product  # lowercase model name

def product_description_view(request, iddata):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        update_activity(request)
        product_description = ""

        # Get the product instance
        product_instance = get_object_or_404(product, product_id=iddata)  # or pk=iddata based on your field

        if request.method == "POST":
            action = request.POST.get("action")
        
            if action == "generate":
                user_message = (
                    "Please write a description that highlights the product's benefits, "
                    "appeals to the target audience, and sounds engaging for use on an e-commerce website. "
                    "Keep the tone professional yet persuasive."
                )
                product_description = groq_chatbot_response(user_message)

            elif action == "save":
                product_description = request.POST.get("product_description", "")
                product_instance.product_description = product_description  # match your model field
                product_instance.save()
                return redirect("size_price_product", iddata=iddata)

        else:
            product_description = product_instance.product_description

        return render(request, 'product/product_description.html', {
            'iddata': iddata,
            'product_description': product_description,
        })



# Initialize Groq client
client = Groq(api_key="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")
logger = logging.getLogger(__name__)

def groq_chatbot_response(user_message):
    """Get a response from the Groq LLaMA model."""
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": user_message}],
        model="llama3-8b-8192",
    )
    return chat_completion.choices[0].message.content



def definition_for_customisable(request,iddata):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()
    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')  # or any logout page
    else:
        if request.method == 'POST':
            image_1 = request.FILES.get('product_cust_image1')
            image_2 = request.FILES.get('product_cust_image2')
            rembg1 = request.POST.get('agreermbg1')
            rembg2 = request.POST.get('agreermbg2')
            product_cust_image1 = None
            product_cust_image2 = None

            if rembg1 == 'on':
                    if image_1:
                        img = Image.open(image_1)

                        # Remove background
                        output = remove(img)

                        # Convert image to binary
                        img_io = BytesIO()
                        output.save(img_io, format='PNG')
                        binary_data = img_io.getvalue()
                        print(onnxruntime.get_device())  # Will print "GPU" if using GPU, otherwise "CPU"  
                        product_cust_image1 = binary_data
            else:
                     product_cust_image1 = image_1.read()

            if rembg2 == 'on':
                    if image_2:
                        img = Image.open(image_2)

                        # Remove background
                        output = remove(img)

                        # Convert image to binary
                        img_io = BytesIO()
                        output.save(img_io, format='PNG')
                        binary_data = img_io.getvalue()
                        print(onnxruntime.get_device())  # Will print "GPU" if using GPU, otherwise "CPU"  
                        product_cust_image2 = binary_data
            else:
                     product_cust_image2 = image_2.read()
            product_cust_data = Customised_Product(product_id = iddata,image1 = product_cust_image1,image2 = product_cust_image2)
            product_cust_data.save()
            return redirect('customisable_product_form_2',iddata = iddata)

        else:
            return render(request, 'product/customisable_product_form_1.html')


def definition_for_customisable_2(request, iddata):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()

    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')
    else:
        if request.method == 'POST':
            # Use request.POST for text input fields
            cust_data = Customised_Product.objects.get(product_id=iddata)

            cust_data.image1_popup1_x = request.POST.get('image1_popup1_x')
            cust_data.image1_popup1_y = request.POST.get('image1_popup1_y')
            cust_data.image1_popup1_width = request.POST.get('image1_popup1_width')
            cust_data.image1_popup1_height = request.POST.get('image1_popup1_height')

            cust_data.image1_popup2_x = request.POST.get('image1_popup2_x')
            cust_data.image1_popup2_y = request.POST.get('image1_popup2_y')
            cust_data.image1_popup2_width = request.POST.get('image1_popup2_width')
            cust_data.image1_popup2_height = request.POST.get('image1_popup2_height')

            cust_data.image2_popup1_x = request.POST.get('image2_popup1_x')
            cust_data.image2_popup1_y = request.POST.get('image2_popup1_y')
            cust_data.image2_popup1_width = request.POST.get('image2_popup1_width')
            cust_data.image2_popup1_height = request.POST.get('image2_popup1_height')

            cust_data.image2_popup2_x = request.POST.get('image2_popup2_x')
            cust_data.image2_popup2_y = request.POST.get('image2_popup2_y')
            cust_data.image2_popup2_width = request.POST.get('image2_popup2_width')
            cust_data.image2_popup2_height = request.POST.get('image2_popup2_height')

            cust_data.save()
            return redirect("product_description", iddata=iddata)

        else:
            cust_data = Customised_Product.objects.get(product_id=iddata)
            if cust_data.image1:
                cust_data.image1 = base64.b64encode(cust_data.image1).decode('utf-8')
            if cust_data.image2:
                cust_data.image2 = base64.b64encode(cust_data.image2).decode('utf-8')

            context = {
                'cust_data_image1': cust_data.image1,
                'cust_data_image2': cust_data.image2,
            }
            return render(request, 'product/customisable_product_form_2.html', context)


def view_customization(request,iddata):
    user_id = request.session.get('user_id')
    activity = ActivityStatus.objects.filter(id=user_id).first()

    if activity and timezone.now() - activity.activity_status > timedelta(days=7):
        activity.activity_status = None
        activity.save()
        return redirect('logout')
    else:
        if request.method == 'POST':
            image1_popup1 = request.FILES.get('image1_popup1')
            image1_popup2 = request.FILES.get('image1_popup2')
            image2_popup1 = request.FILES.get('image2_popup1')
            image2_popup2 = request.FILES.get('image2_popup2')
            rembg11 = request.POST.get('agreermbg11')
            rembg12 = request.POST.get('agreermbg12')
            rembg21 = request.POST.get('agreermbg21')
            rembg22 = request.POST.get('agreermbg22')
            main_image1_popup1 = None
            main_image1_popup2 = None
            main_image2_popup1 = None
            main_image2_popup2 = None

            if rembg11 == 'on':
                    if image1_popup1:
                        img = Image.open(image1_popup1)

                        # Remove background
                        output = remove(img)

                        # Convert image to binary
                        img_io = BytesIO()
                        output.save(img_io, format='PNG')
                        binary_data = img_io.getvalue()
                        print(onnxruntime.get_device())  # Will print "GPU" if using GPU, otherwise "CPU"  
                        main_image1_popup1 = binary_data
            else:
                if image1_popup1:
                     main_image1_popup1 = image1_popup1.read()

            if rembg12 == 'on':
                    if image1_popup2:
                        img = Image.open(image1_popup2)

                        # Remove background
                        output = remove(img)

                        # Convert image to binary
                        img_io = BytesIO()
                        output.save(img_io, format='PNG')
                        binary_data = img_io.getvalue()
                        print(onnxruntime.get_device())  # Will print "GPU" if using GPU, otherwise "CPU"  
                        main_image1_popup2 = binary_data
            else:
                if image1_popup2:
                     main_image1_popup2 = image1_popup2.read()

            if rembg21 == 'on':
                    if image2_popup1:
                        img = Image.open(image2_popup1)
                        # Remove background
                        output = remove(img)
                        # Convert image to binary
                        img_io = BytesIO()
                        output.save(img_io, format='PNG')
                        binary_data = img_io.getvalue()
                        print(onnxruntime.get_device())
                        main_image2_popup1 = binary_data
            else:
                if image2_popup1:
                        main_image2_popup1 = image2_popup1.read()

            if rembg22 == 'on':
                    if image2_popup2:
                        img = Image.open(image2_popup2)
                        # Remove background
                        output = remove(img)
                        # Convert image to binary
                        img_io = BytesIO()
                        output.save(img_io, format='PNG')
                        binary_data = img_io.getvalue()
                        print(onnxruntime.get_device())
                        main_image2_popup2 = binary_data
            else:
                if image2_popup2:
                        main_image2_popup2 = image2_popup2.read()

            cust_data = Customised_Product.objects.get(product_id = iddata)
            if cust_data.image1:
                cust_data.image1 = base64.b64encode(cust_data.image1).decode('utf-8')
            if cust_data.image2:
                cust_data.image2 = base64.b64encode(cust_data.image2).decode('utf-8')
            if image1_popup1:
                cust_data.image1_popup1 = base64.b64encode(main_image1_popup1).decode('utf-8')
            if image1_popup2:
                cust_data.image1_popup2 = base64.b64encode(main_image1_popup2).decode('utf-8')
            if image2_popup1:
                cust_data.image2_popup1 = base64.b64encode(main_image2_popup1).decode('utf-8')
            if image2_popup2:
                cust_data.image2_popup2 = base64.b64encode(main_image2_popup2).decode('utf-8')
            context={
                'cust_data':cust_data,
                'method':'post'
                }

            return render(request,'product/view_customisation.html',context)
        else:
            cust_data = Customised_Product.objects.get(product_id = iddata)
            if cust_data.image1:
                cust_data.image1 = base64.b64encode(cust_data.image1).decode('utf-8')
            if cust_data.image2:
                cust_data.image2 = base64.b64encode(cust_data.image2).decode('utf-8')
            context={
                'cust_data':cust_data
                }
            return render(request,'product/view_customisation.html',context)