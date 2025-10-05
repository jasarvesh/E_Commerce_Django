from django.db import models

class Questions(models.Model):
    QUESTION_TYPE_CHOICES = [
        ('FAQ', 'FAQ'),
        ('General', 'General'),
    ]

    id = models.AutoField(primary_key=True)
    question_type = models.CharField(max_length=10, choices=QUESTION_TYPE_CHOICES, default='General')
    question = models.TextField()
    answer = models.TextField()
    views = models.IntegerField(default=1)

    def __str__(self):
        return self.answer

    class Meta:
        db_table = 'questionfaqs'
        ordering = ['id']
