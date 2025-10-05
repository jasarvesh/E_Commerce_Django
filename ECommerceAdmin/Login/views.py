from django.shortcuts import render,redirect
from django.urls import reverse
from .models import *
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.conf import settings
import random
import re
from .models import UserAuthentication, Adminregistration,validate_password

def logout(request):
    request.session.flush()  # Clears all session data
    return redirect(request.META.get('HTTP_REFERER', 'login'))

# Create your views here.
def login(request):
    errors = {}

    if request.method == "POST":
        login_identifier = request.POST.get("login_identifier")
        password = request.POST.get("password")

        # Check if user exists with email or phone number
        
        user_auth = UserAuthentication.objects.filter(id=login_identifier).first()
        if user_auth:
            

            if user_auth and password == user_auth.password:
                if user_auth.id[0] == 'A' and user_auth.id[1:3] == 'SU':
                    messages.success(request, "Login successful!")
                    request.session['user_id'] = user_auth.id    
                    request.session['username'] = f"{user_auth.name}"
                    return redirect("home")

                elif user_auth.id[:3] == 'ADM' and user_auth.password == 'Welcome@123':
                    messages.success(request, "Login successful!")
                    request.session['user_id'] = user_auth.id    
                    request.session['username'] = f"{user_auth.name}"
                    return redirect("reset_password")

                elif user_auth.id[0] == 'A' and user_auth.id[1:3] == 'DM':
                    messages.success(request, "Login successful!")
                    request.session['user_id'] = user_auth.id    
                    request.session['username'] = f"{user_auth.name}"
                    return redirect("questions")
                
            else:
                errors["password"] = "Incorrect password."
        else:
            errors["login_identifier"] = "User does not exist."

    print(errors)
    return render(request, "Login/login.html", {"errors": errors})

def generate_user_id(ph_no):
    ph_no_str = str(ph_no)
    last_admin = Adminregistration.objects.order_by('-id').first()
    if last_admin and last_admin.id.startswith('ADM'):
        last_id_num = int(last_admin.id[8:])
        new_id_num = last_id_num + 1 
        return f"ADM{ph_no_str[5:]}{new_id_num}"
    else:
        return f"ADM{ph_no_str[5:]}1"

def register(request):
    errors = {}

    if request.method == "POST":
        first_name = request.POST.get("f_name")
        last_name = request.POST.get("l_name")
        email = request.POST.get("email")
        ph_no = request.POST.get("ph_no")
        idn = generate_user_id(ph_no)
        password = "Welcome@123"
        

       

        try:
            # Create user instance
            admin = Adminregistration(
                id = idn,
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone_number=ph_no
                
            )

            user = UserAuthentication(
                id = idn,
                name = first_name + " " + last_name,
                password = password
                )

            

            # Run validations
            admin.full_clean()  # This will trigger model validators
           

            # Save if no errors
            if not errors:
                admin.save()
                user.save()
               
                context = {
                    "show_modal": True,
                    "modal_title": "Success",
                    "modal_message": "Your account has been created successfully.",
                    "modal_button_text": "Go to Login",
                    "modal_redirect_url": reverse("login")  # Redirect to login page
                }
                
                return redirect("register")

        except ValidationError as e:
            for field, field_errors in e.message_dict.items():
                errors[field] = field_errors[0]  # Store only first error for each field
            print(errors)

    return render(request, "Login/register.html", {"errors": errors})

def forgot_password(request):
    if request.method == "POST":
        email = request.POST.get("email")

        if Adminregistration.objects.filter(email=email).exists():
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
            return redirect("reset_password")  #  You'll create this next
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
                user = Adminregistration.objects.get(email=email)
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
            except Adminregistration.DoesNotExist:
                error = "User not found."

    return render(request, "Login/reset_password.html", {
        "error": error,
        "success": success,
        "error_new": error_new,
        "error_confirm": error_confirm,
    })

def admin_reset_password(request):
     error = ""
     success = ""
     error_new = ""
     error_confirm = ""

     if request.method == "POST":
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")
        user_id = request.session.get('user_id')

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
                
                user_auth = UserAuthentication.objects.get(id=user_id)
                user_auth.password = new_password
                user_auth.save()

                success = "Password has been successfully reset."
                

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
            except Adminregistration.DoesNotExist:
                error = "User not found."

     return render(request, "Login/reset_password.html", {
        "error": error,
        "success": success,
        "error_new": error_new,
        "error_confirm": error_confirm,
    })

  