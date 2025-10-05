from django.db import models

# Create your models here.
class category_of_product(models.Model):
    category_name = models.TextField()
    category_image = models.BinaryField(null=True,blank=True)
    ep1 = models.TextField(null=True,blank=True)
    ep2 = models.TextField(null=True,blank=True)
    ep3 = models.TextField(null=True,blank=True)
    ep4 = models.TextField(null=True,blank=True)
    ep5 = models.TextField(null=True,blank=True)
    ep6 = models.TextField(null=True,blank=True)
    ep7 = models.TextField(null=True,blank=True)

    def __str__(self):
        return self.id

    class Meta:
        db_table = 'product_category'

class type_of_product(models.Model):
    type_name = models.TextField()
    ep1 = models.TextField(null=True,blank=True)
    ep2 = models.TextField(null=True,blank=True)
    ep3 = models.TextField(null=True,blank=True)
    ep4 = models.TextField(null=True,blank=True)
    ep5 = models.TextField(null=True,blank=True)
    ep6 = models.TextField(null=True,blank=True)
    ep7 = models.TextField(null=True,blank=True)

    def __str__(self):
        return self.id

    class Meta:
        db_table = 'product_type'

