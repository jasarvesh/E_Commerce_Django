from django.shortcuts import render,redirect
from login.models import Registration, validate_password,UserAuthentication,ActivityStatus
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.conf import settings
import random
import re
from django.contrib import messages
from django.utils import timezone
from datetime import datetime, timedelta
from django.core.validators import validate_email
from django.urls import reverse
from login.views import update_activity

# Create your views here.

def profile_details(request):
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
        username= request.session.get('username')
        return render(request,'Profile/profile.html', {'username':username,'is_buyer_logged_in':is_buyer_logged_in})

def user_profile(request):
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
        username= request.session.get('username')
        user_id = request.session.get('user_id')
        user_detail = Registration.objects.filter(id=user_id).first()
        return render(request,'Profile/userprofile.html', {'username':username,'user':user_detail,'is_buyer_logged_in':is_buyer_logged_in})

def edit_profile(request):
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
        username= request.session.get('username')
        user_id = request.session.get('user_id')
        user_detail = Registration.objects.filter(id=user_id).first()

        if request.method == 'POST':
            user_detail.first_name = request.POST.get('first_name')
            user_detail.last_name = request.POST.get('last_name')
            user_detail.ep1 = request.POST.get('address')
            user_detail.ep2 = request.POST.get('city')
            user_detail.ep4 = request.POST.get('pincode')
            user_detail.ep3 = request.POST.get('state')
            user_detail.save()
            request.session['username']= user_detail.first_name + ' ' +  user_detail.last_name
            return redirect('user_profile')

        return render(request, 'Profile/editprofile.html', {'username':username,'user': user_detail,'is_buyer_logged_in':is_buyer_logged_in})

def is_valid_phone(phone):
    # Simple pattern for 10-digit numbers, e.g., Indian mobile numbers
    return re.fullmatch(r'^[6-9]\d{9}$', phone) is not None

def change_phone(request):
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
            new_phone = request.POST.get('phone')

            if not is_valid_phone(new_phone):
                messages.error(request, "Invalid phone number. Please enter a valid 10-digit number.")
                return render(request, 'Profile/changephone.html', {'username': username})

            try:
                profile = Registration.objects.get(id=user_id)
                profile.phone_number = new_phone
                profile.save()
                messages.success(request, "Phone number updated successfully.")
                context = {
                        "show_modal": True,
                        "modal_title": "Success",
                        "modal_message": "Your Phone Number has been successfully Changed. You can now log in with your new credentials.",
                        "modal_button_text": "Continue",
                        "modal_redirect_url": reverse("user_profile")  # Redirect to login page
                    }
                return render(request, "Profile/changephone.html", context)  # or wherever you want to redirect
            except Registration.DoesNotExist:
                messages.error(request, "User profile not found.")

        return render(request, 'Profile/changephone.html', {'username': username,'is_buyer_logged_in':is_buyer_logged_in})

def change_email(request):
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
            new_email = request.POST.get('email')

            # Validate email format
            try:
                validate_email(new_email)
            except ValidationError:
                messages.error(request, "Invalid email format.")
                return render(request, 'Profile/changeemail.html', {'username': username,'is_buyer_logged_in':is_buyer_logged_in})

            # Update email in User model
            try:
                user = Registration.objects.get(id=user_id)
                user.email = new_email
                user.save()
                messages.success(request, "Email updated successfully.")
                context = {
                        "show_modal": True,
                        "modal_title": "Success",
                        "modal_message": "Your Email has been successfully Changed. You can now log in with your new credentials.",
                        "modal_button_text": "Continue",
                        "modal_redirect_url": reverse("user_profile")  # Redirect to login page
                    }
                return render(request, "Profile/changeemail.html", context)  # replace with the correct redirect view name
            except Registration.DoesNotExist:
                messages.error(request, "User not found.")

        return render(request, 'Profile/changeemail.html', {'username': username,'is_buyer_logged_in':is_buyer_logged_in})

def confirmation(request,data):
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
        username= request.session.get('username')
        return render(request,'Profile/confirmation.html',{'username':username, 'data':data,'is_buyer_logged_in':is_buyer_logged_in})



def send_otp(request,data):
    user_id = request.session.get('user_id')
    user_detail = Registration.objects.filter(id=user_id).first()
    otp = random.randint(100000, 999999)
    request.session['reset_email'] = user_detail.email
    request.session['otp'] = str(otp)

    send_mail(
                subject='Your Verification OTP ',
                message=f'Your OTP for resetting the password is: {otp}',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user_detail.email],
                fail_silently=False,
            )

    return redirect('verify_otp_for_changes', data=data)  # 👈 Redirect to OTP verification page

def verify_otp_for_changes(request,data):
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
        error = ""
        success = ""
        username= request.session.get('username')
        if request.method == "POST":
            user_input_otp = request.POST.get("otp")
            actual_otp = request.session.get("otp")

            if user_input_otp == actual_otp:
                success = "OTP verified successfully. You can now reset your password."
                if data == 'email':
                    return redirect('change_email')
                elif data=='phone number':
                    return redirect('change_phone')
                elif data=='password':
                    print('change password')
                    return redirect('change_password') # 👈 You'll create this next
            else:
                error = "Invalid OTP. Please try again."

        return render(request, "Profile/verification.html", {"error": error, "success": success, 'data':data,'username':username,'is_buyer_logged_in':is_buyer_logged_in})

def change_password(request):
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
        error = ""
        success = ""
        error_new = ""
        error_confirm = ""
        username= request.session.get('username')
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
                    return render(request, "Profile/changepassword.html", context)

                except ValidationError as ve:
                    error_new = ve.messages[0]
                except Registration.DoesNotExist:
                    error = "User not found."

        return render(request, "Profile/changepassword.html", {
            "error": error,
            "success": success,
            "error_new": error_new,
            "error_confirm": error_confirm,
            'username':username,
            'is_buyer_logged_in':is_buyer_logged_in
        })