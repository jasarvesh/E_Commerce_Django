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
        
class UserAuthentication(models.Model):
    id = models.CharField(max_length=255, unique=True,primary_key=True)
    name = models.CharField(max_length=100)
    password = models.CharField(
        max_length=16,  # Ensures max length of 16
        validators=[MinLengthValidator(8), MaxLengthValidator(16), validate_password]
    )

    def __str__(self):
        return self.name

    class Meta:
        db_table = "user_authentication"


      

class Adminregistration(models.Model):
    id = models.CharField(max_length=255, unique=True,primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True, validators=[EmailValidator()])
    phone_number = models.CharField(
        max_length=15, 
        unique=True, 
        validators=[RegexValidator(r'^\d{10}$', "Enter a valid 10-digit phone number.")]
    )
    
    ep1 = models.TextField(null=True,blank=True)
    ep2 = models.TextField(null=True,blank=True)
    ep3 = models.TextField(null=True,blank=True)
    ep4 = models.TextField(null=True,blank=True)
    ep5 = models.TextField(null=True,blank=True)
    ep6 = models.TextField(null=True,blank=True)
    ep7 = models.TextField(null=True,blank=True)
    ep8 = models.TextField(null=True,blank=True)
    ep9 = models.TextField(null=True,blank=True)
    ep10 = models.TextField(null=True,blank=True)
    ep11 = models.TextField(null=True,blank=True)
    ep12 = models.TextField(null=True,blank=True)
    ep13 = models.TextField(null=True,blank=True)
    ep14 = models.TextField(null=True,blank=True)
    ep15 = models.TextField(null=True,blank=True)
    ep16 = models.TextField(null=True,blank=True)
    ep17 = models.TextField(null=True,blank=True)
    ep18 = models.TextField(null=True,blank=True)
    ep19 = models.TextField(null=True,blank=True)
    ep20 = models.TextField(null=True,blank=True)

    def clean(self):
        """Custom validation for unique email and phone number."""
        if Adminregistration.objects.filter(email=self.email).exists():
            raise ValidationError({"email": "Email already exists."})
        if Adminregistration.objects.filter(phone_number=self.phone_number).exists():
            raise ValidationError({"phone_number": "Phone number already exists."})

    def __str__(self):
        return self.email

    class Meta:
        db_table = "adminregistration"

class ActivityStatus(models.Model):
    id = models.CharField (max_length=13, primary_key=True)
    activity_status = models.DateTimeField(null=True, blank=True)
    ef1 = models.TextField(null=True,blank=True)
    ef2 = models.TextField(null=True,blank=True)
    ef3 = models.TextField(null=True,blank=True)
    ef4 = models.TextField(null=True,blank=True)
    ef5 = models.TextField(null=True,blank=True)
    

    def __str__(self):
        return self.activity_status

    class Meta:
        db_table = "activity status"