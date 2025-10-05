from django.db import models
from django.core.validators import (
    EmailValidator,
    MinLengthValidator,
    RegexValidator,
    ValidationError
)

class ContactTicket(models.Model):
    CATEGORY_CHOICES = [
        ('technical_support', 'Technical Support'),
        ('billing', 'Billing'),
        ('sales', 'Sales'),
        ('feedback', 'Feedback'),
        ('general_inquiry', 'General Inquiry'),
    ]

    full_name = models.CharField(
        max_length=100,
        validators=[
            RegexValidator(
                regex=r'^[A-Za-z\s]+$',
                message="Full name should contain only letters and spaces."
            )
        ],
        help_text="User's full name"
    )

    email = models.EmailField(
        validators=[
            EmailValidator(message="Enter a valid email address."),
        ],
        help_text="User's email address"
    )

    subject = models.CharField(
        max_length=200,
        validators=[
            MinLengthValidator(10, message="Subject should be at least 10 characters long.")
        ],
        help_text="Short summary of the issue or request"
    )

    message = models.TextField(
        validators=[
            MinLengthValidator(20, message="Please provide a more detailed message (minimum 20 characters).")
        ],
        help_text="Detailed explanation of the issue"
    )

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        help_text="Helps route the ticket to the correct team"
    )

    submitted_date = models.DateField(auto_now_add=True)  # Automatically sets the date when created
    submitted_time = models.TimeField(auto_now_add=True)  # Automatically sets the time when created

    def __str__(self):
        return f"{self.subject} from {self.full_name}"

    class Meta:
        db_table = 'user_contact_tickets'
