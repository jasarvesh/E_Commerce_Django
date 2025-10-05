from django.db import models

# Create your models here.
class review_of_product(models.Model):
    user_id = models.CharField(max_length=30)
    product_id = models.CharField(max_length=30)
    review = models.TextField()
    rating = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.user_id} for product {self.product_id}"

    class Meta:
        db_table = 'review_of_product'


class review_image(models.Model):
    review_id = models.IntegerField()
    image = models.BinaryField(null=True,blank=True)

    def _str__(self):
        return f"Image for review {self.review_id}"

    class Meta:
        db_table = 'review_image'
