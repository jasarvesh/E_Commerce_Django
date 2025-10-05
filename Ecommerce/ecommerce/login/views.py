# ==== IMPROVED VIEWS.PY ====from django.shortcuts import render, redirect
from django.shortcuts import render,redirect
from django.urls import reverse
from .models import *
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.conf import settings
import random
import re
from .models import Registration, validate_password

def register(request):
    errors = {}

    if request.method == "POST":
        first_name = request.POST.get("f_name")
        last_name = request.POST.get("l_name")
        email = request.POST.get("email")
        phone_number = request.POST.get("ph_number")
        password = request.POST.get("password")
        confirm_password = request.POST.get("con_password")

        # Password match validation
        if password != confirm_password:
            errors["con_password"] = "Passwords do not match."



        try:
            # Create user instance
            buyer = Registration(
                id = "123455677",
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone_number=phone_number
                
            )

            user = UserAuthentication(
                id = "123455677",
                name = first_name + " " + last_name,
                password = password
                )

            # Run validations
            buyer.full_clean()  # This will trigger model validators
            user.full_clean()

            # Save if no errors
            if not errors:
                buyer.save()
                user.save()
                request.POST = None
                context = {
                    "show_modal": True,
                    "modal_title": "Success",
                    "modal_message": "Your account has been created successfully.",
                    "modal_button_text": "Go to Login",
                    "modal_redirect_url": reverse("login")  # Redirect to login page
                }
                return render(request, "Login/register.html", context)

        except ValidationError as e:
            for field, field_errors in e.message_dict.items():
                errors[field] = field_errors[0]  # Store only first error for each field
            print(errors)

    return render(request, "Login/register.html", {"errors": errors})



def logout(request):
    request.session.flush()  # Clears all session data
    return redirect(request.META.get('HTTP_REFERER', 'start_page'))  # Redirects to the previous page or 'start_page'

def start_page(request):
    username = request.session.get('username')
    return render(request,'start_page.html',{'username':username})

def login(request):
    errors = {}

    if request.method == "POST":
        login_identifier = request.POST.get("login_identifier")
        password = request.POST.get("password")

        # Check if user exists with email or phone number
        user = Registration.objects.filter(email=login_identifier).first() or \
               Registration.objects.filter(phone_number=login_identifier).first()

        if user:
            user_auth = UserAuthentication.objects.filter(id=user.id).first()

            if user_auth and password == user_auth.password:
                messages.success(request, "Login successful!")
                request.session['user_id'] = user.id    
                request.session['username'] = f"{user.first_name} {user.last_name}"
                return redirect("start_page")
            else:
                errors["password"] = "Incorrect password."
        else:
            errors["login_identifier"] = "User does not exist."

    return render(request, "Login/login.html", {"errors": errors})

def addSeller(request):
    errors = {}
    if request.method == 'POST':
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
        if  gst_cert:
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
        
        count = Seller.objects.all()
        if count:
            count = len(count)
        else:
            count = 0
            
        idn = f"SEL{int(count)+1:010d}"  # Generate Ward ID
        id_check = Seller.objects.all()
        if id_check:
            id_check_entry = id_check[-1]
            if id_check_entry[0] == idn:
                idn = f"SEL{int(count)+2:010d}"
        
        seller = Seller(id = idn,
                        name=name,
                        e_mail=e_mail, 
                        ph_no=ph_no, 
                        profile_pic=profile_pic,
                        business_name=business_name,
                        business_type=business_type,
                        sectors = sectors,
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
                        micr_code= micr_code,
                        upi_id=upi_id,
                        gst_cert=gst_cert,
                        business_reg_cert=business_reg_cert,
                        passbook=passbook,
                        add_proof=add_proof)
        try:
            seller.full_clean()
            seller.save()
        except ValidationError as e:
            errors = e.message_dict
    return render(request, 'Login/seller_registration.html', {'errors': errors})


def forgot_password(request):
    if request.method == "POST":
        email = request.POST.get("email")

        if Registration.objects.filter(email=email).exists():
            otp = random.randint(100000, 999999)
            request.session['reset_email'] = email
            request.session['otp'] = str(otp)

            send_mail(
                subject='Your OTP for Password Reset',
                message=f'Your OTP for resetting the password is: {otp}',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False,
            )

            return redirect('verify_otp')  # 👈 Redirect to OTP verification page

        else:
            error = "This email is not registered."
            return render(request, "Login/forgot_password.html", {"error": error})

    return render(request, "Login/forgot_password.html")

def verify_otp(request):
    error = ""
    success = ""

    if request.method == "POST":
        user_input_otp = request.POST.get("otp")
        actual_otp = request.session.get("otp")

        if user_input_otp == actual_otp:
            success = "OTP verified successfully. You can now reset your password."
            return redirect("reset_password")  # 👈 You'll create this next
        else:
            error = "Invalid OTP. Please try again."

    return render(request, "Login/verify_otp.html", {"error": error, "success": success})

def reset_password(request):
    error = ""
    success = ""
    error_new = ""
    error_confirm = ""

    if request.method == "POST":
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")
        email = request.session.get("reset_email")

        if not new_password or not confirm_password:
            error = "All fields are required."
        elif new_password != confirm_password:
            error_confirm = "Passwords do not match."
        elif len(new_password) < 8 or len(new_password) > 16:
            error_new = "Password must be between 8 and 16 characters."
        else:
            try:
                # Validate using your custom validator
                validate_password(new_password)

                # Update password
                user = Registration.objects.get(email=email)
                user_auth = UserAuthentication.objects.get(id=user.id)
                user_auth.password = new_password
                user_auth.save()

                success = "Password has been successfully reset."
                request.session.pop("reset_email", None)
                request.session.pop("otp", None)

                context = {
                    "show_modal": True,
                    "modal_title": "Success",
                    "modal_message": "Your password has been successfully reset. You can now log in with your new credentials.",
                    "modal_button_text": "Go to Login",
                    "modal_redirect_url": reverse("login")  # Redirect to login page
                }
                return render(request, "Login/reset_password.html", context)

            except ValidationError as ve:
                error_new = ve.messages[0]
            except Registration.DoesNotExist:
                error = "User not found."

    return render(request, "Login/reset_password.html", {
        "error": error,
        "success": success,
        "error_new": error_new,
        "error_confirm": error_confirm,
    })