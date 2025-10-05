from django.db import models
from django.core.validators import RegexValidator, MinLengthValidator, MaxLengthValidator, EmailValidator, URLValidator
from django.core.exceptions import ValidationError
import re

def validate_password(value):
    """Password must have at least 1 uppercase, 1 lowercase, 1 digit, and 1 special character."""
    if not re.search(r'[A-Z]', value):
        raise ValidationError("Password must contain at least one uppercase letter.")
    if not re.search(r'[a-z]', value):
        raise ValidationError("Password must contain at least one lowercase letter.")
    if not re.search(r'\d', value):
        raise ValidationError("Password must contain at least one number.")
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', value):
        raise ValidationError("Password must contain at least one special character.")





class Seller(models.Model):
    id = models.CharField (max_length=18, primary_key=True)
    name = models.CharField(
        max_length=100,
        validators=[MinLengthValidator(2, "Name must be at least 2 characters long")]
    )

    e_mail = models.EmailField(
        max_length=100,
        unique=True,
        validators=[EmailValidator(message="Enter a valid email address")]
    )

    ph_no = models.CharField(
        max_length=10,
        validators=[RegexValidator(r'^\d{10}$', message="Enter a valid 10-digit phone number")]
    )

    profile_pic = models.BinaryField(null=True, blank=True)

    business_name = models.CharField(
        max_length=100,
        validators=[MinLengthValidator(2, "Business Name must be at least 2 characters long")]
    )

    business_type = models.CharField(max_length=100)
    sectors = models.CharField(max_length=100)

    gst_no = models.CharField(
        max_length=15,
        null=True,
        blank=True,
        validators=[RegexValidator(r'^\d{2}[A-Z]{5}\d{4}[A-Z]{1}[A-Z\d]{1}[Z]{1}[A-Z\d]{1}$',
                                   message="Enter a valid GST number")]
    )

    pan_no = models.CharField(
        max_length=10,
        validators=[RegexValidator(r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$', message="Enter a valid PAN number")]
    )

    business_reg_no = models.CharField(
        max_length=21,
        validators=[MinLengthValidator(5, "Business Registration Number must be at least 5 characters long")]
    )

    web_link = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        validators=[URLValidator(message="Enter a valid website URL")]
    )

    house_no = models.CharField(max_length=50)
    street_add = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=50)

    pincode = models.CharField(
        max_length=6,
        validators=[RegexValidator(r'^\d{6}$', message="Enter a valid 6-digit pincode")]
    )

    acc_holder_name = models.CharField(
        max_length=100,
        validators=[MinLengthValidator(2, "Account holder name must be at least 2 characters long")]
    )

    bank_name = models.CharField(max_length=50)

    account_no = models.CharField(
        max_length=20,
        validators=[RegexValidator(r'^\d{9,18}$', message="Enter a valid bank account number")]
    )

    ifsc_code = models.CharField(
        max_length=11,
        validators=[RegexValidator(r'^[A-Z]{4}0[A-Z0-9]{6}$', message="Enter a valid IFSC code")]
    )
    
    micr_code = models.CharField(
        max_length=9,
        validators=[RegexValidator(r'^\d{9}$', message="Enter a valid 9-digit MICR code")]
    )


    upi_id = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        validators=[RegexValidator(r'^[\w.-]+@[\w]+$', message="Enter a valid UPI ID")]
    )

    gst_cert = models.BinaryField(null=True, blank=True)
    business_reg_cert = models.BinaryField()
    passbook = models.BinaryField()
    add_proof = models.BinaryField()
    
    ch1=models.CharField(max_length=255, null = True, blank=True)
    ch2=models.CharField(max_length=255, null = True, blank=True)
    ch3=models.CharField(max_length=255, null = True, blank=True)
    ch4=models.CharField(max_length=255, null = True, blank=True)
    ch5=models.CharField(max_length=255, null = True, blank=True)
    ch6=models.CharField(max_length=255, null = True, blank=True)
    ch7=models.CharField(max_length=255,null = True, blank=True)
    ch8=models.CharField(max_length=255, null = True, blank=True)
    ch9=models.CharField(max_length=255, null = True, blank=True)
    ch10=models.CharField(max_length=255,null = True, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = "seller"