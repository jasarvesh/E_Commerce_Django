import random
import string
from django.shortcuts import render, redirect
from django.core.exceptions import ValidationError
from .models import Seller
from Login.models import UserAuthentication, ActivityStatus

def generate_seller_id(ph_no):
    ph_no_str = str(ph_no)
    last_seller = Seller.objects.order_by('-id').first()
    if last_seller and last_seller.id.startswith('SEL'):
        last_id_num = int(last_seller.id[8:])
        new_id_num = last_id_num + 1 
        return f"SEL{ph_no_str[5:]}{new_id_num}"
    else:
        return f"SEL{ph_no_str[5:]}1"
    
    
'''
def generate_password():
    while True:
        password = ''.join(random.choices(string.ascii_uppercase, k=2) +
                           random.choices(string.ascii_lowercase, k=3) +
                           random.choices(string.digits, k=2) +
                           random.choices('@', k=1) +
                           random.choices(string.ascii_letters + string.digits + '@', k=2))
        password = ''.join(random.sample(password, len(password)))  # shuffle
        if (any(c.isupper() for c in password) and 
            any(c.islower() for c in password) and 
            any(c.isdigit() for c in password) and 
            '@' in password and len(password) == 10):
            return password
'''

def addSeller(request):
    errors = {}
    if request.method == 'POST':
        
        password = 'Welcome@123'

        name = request.POST.get('name')
        e_mail = request.POST.get('e_mail')
        ph_no = request.POST.get('ph_no')
        profile_pic = request.FILES.get('profile_pic')
        if profile_pic:
            profile_pic = profile_pic.read()
        business_name = request.POST.get('business_name')
        business_type = request.POST.get('business_type')
        sectors = request.POST.get('sectors')
        gst_no = request.POST.get('gst_no')
        pan_no = request.POST.get('pan_no')
        business_reg_no = request.POST.get('business_reg_no')
        web_link = request.POST.get('web_link')
        house_no = request.POST.get('house_no')
        street_add = request.POST.get('street_add')
        city = request.POST.get('city')
        state = request.POST.get('state')
        pincode = request.POST.get('pincode')
        acc_holder_name = request.POST.get('acc_holder_name')
        account_no = request.POST.get('account_no')
        bank_name = request.POST.get('bank_name')
        ifsc_code = request.POST.get('ifsc_code')
        micr_code = request.POST.get('micr_code')
        upi_id = request.POST.get('upi_id')

        gst_cert = request.FILES.get('gst_cert')
        if gst_cert:
            gst_cert = gst_cert.read()
        business_reg_cert = request.FILES.get('business_reg_cert')
        if business_reg_cert:
            business_reg_cert = business_reg_cert.read()
        passbook = request.FILES.get('passbook')
        if passbook:
            passbook = passbook.read()
        add_proof = request.FILES.get('add_proof')
        if add_proof:
            add_proof = add_proof.read()

        idn = generate_seller_id(ph_no)
        seller = Seller(id=idn,
                        name=name,
                        e_mail=e_mail, 
                        ph_no=ph_no, 
                        profile_pic=profile_pic,
                        business_name=business_name,
                        business_type=business_type,
                        sectors=sectors,
                        gst_no=gst_no,
                        pan_no=pan_no,
                        business_reg_no=business_reg_no,
                        web_link=web_link,
                        house_no=house_no,
                        street_add=street_add,
                        city=city,
                        state=state,
                        pincode=pincode,
                        acc_holder_name=acc_holder_name,
                        account_no=account_no,
                        bank_name=bank_name,
                        ifsc_code=ifsc_code,
                        micr_code=micr_code,
                        upi_id=upi_id,
                        gst_cert=gst_cert,
                        business_reg_cert=business_reg_cert,
                        passbook=passbook,
                        add_proof=add_proof)
        user_auth = UserAuthentication(
            id = idn,
            name = name,
            password = password,
            )
        activity = ActivityStatus(
                id = idn,
                activity_status = None
                )
        try:
            seller.full_clean()
            seller.save()
            user_auth.full_clean()
            user_auth.save()
            activity.save()
            print(f"Seller Created! ID: {idn}, Password: {password}")
        except ValidationError as e:
            errors = e.message_dict
    print(errors)
    return render(request, 'Seller/addSeller.html', {'errors': errors})