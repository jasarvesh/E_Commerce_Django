from django.db import models
from django.core.validators import MinValueValidator, MinLengthValidator,MaxValueValidator,RegexValidator
# Create your models here.
class product(models.Model):
    product_id = models.CharField(max_length=23)
    posted_by_id = models.CharField(max_length=23)
    product_name = models.TextField(validators=[MinLengthValidator(2, "Product name must be at least 2 characters long")])
    product_description=models.TextField(null=True,blank=True)
    product_image1 = models.BinaryField()
    product_image2 = models.BinaryField(null=True,blank=True)
    product_image3 = models.BinaryField(null=True,blank=True)
    product_image4 = models.BinaryField(null=True,blank=True)
    product_image5 = models.BinaryField(null=True,blank=True)
    product_image6 = models.BinaryField(null=True,blank=True)
    product_image7 = models.BinaryField(null=True,blank=True)
    product_image8 = models.BinaryField(null=True,blank=True)
    product_material = models.TextField(validators=[MinLengthValidator(2, "Material must be at least 2 characters long")])
    product_net_quantity = models.FloatField(validators=[MinValueValidator(0.01)])
    product_colour = models.TextField()
    product_category = models.TextField()
    product_type = models.TextField()
    product_breadth = models.TextField(null=True,blank=True)
    product_length = models.TextField(null=True,blank=True)
    product_height = models.TextField(null=True,blank=True)
    product_weight = models.TextField(null=True,blank=True)
    product_country_of_origin = models.TextField()
    product_manufacturer_info = models.TextField(null=True,blank=True)
    product_importer_info = models.TextField(null=True,blank=True)
    product_packer_info = models.TextField(null=True,blank=True)
    product_supplier_info = models.TextField(null=True,blank=True) # posted by id actual value
    product_contact_info = models.TextField(null=True,blank=True) # posted by id's contact
    product_average_review_rate = models.FloatField(null=True,blank=True)
    product_view_count = models.IntegerField(null=True,blank=True)
    product_no_of_purchase = models.IntegerField(null=True,blank=True)
    product_no_of_returns = models.IntegerField(null=True,blank=True)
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

    def __str__(self):
        return f'{self.product_id}-{self.posted_by_id}'

    class Meta:
        db_table = 'Product'

class product_stock_price_size(models.Model):
    product_id = models.TextField(null=True,blank=True)
    product_size = models.TextField(null=True,blank=True)
    product_price = models.IntegerField(
    null=True, blank=True,
    validators=[MinValueValidator(1, message="Price must be greater than zero")]
)

    product_stock = models.IntegerField(
    null=True, blank=True,
    validators=[MinValueValidator(1, message="Stock must be greater than zero")]
)

    product_discount_price = models.IntegerField(
    null=True, blank=True,
    validators=[MinValueValidator(1, message="Discounted price must be greater than zero")]
)

    product_discount_percentage = models.IntegerField(
    null=True, blank=True,
    validators=[
        MinValueValidator(0, message="Discount must be greater than zero"),
        MaxValueValidator(99, message="Discount must be less than 100%")
    ]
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

    def __str__(self):
        return f'{self.id}-{self.product_id}'

    class Meta:
        db_table = 'Product_stock_price_size'


class product_wishlist(models.Model):
    product_id = models.TextField(null=True,blank=True)
    user_id = models.TextField(null=True,blank=True)
    sps_id = models.IntegerField(null=True,blank=True)
    wishlisted_on = models.DateField(auto_now = True)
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

    def __str__(self):
        return f'{self.id}-{self.product_id}'

    class Meta:
        db_table = 'Product_wishlist'

class cart(models.Model):
    cart_id = models.TextField(null=True,blank=True)
    user_id = models.TextField(null=True,blank=True)
    total_price = models.IntegerField(null=True,blank=True)

    def __str__(self):
        return self.id

    class Meta:
        db_table = 'Cart'

class cart_item(models.Model):
    cart_id = models.TextField(null=True,blank=True)
    product_id = models.TextField(null=True,blank=True)
    sps_id = models.IntegerField(null=True,blank=True)
    added_on = models.DateField(auto_now=True)
    user_id = models.TextField(null=True,blank=True)
    colour = models.TextField(null=True,blank=True)
    quantity = models.IntegerField(null=True,blank=True)
    converted_to_order = models.BooleanField(null=True,blank=True)

    def __str__(self):
        return self.id

    class Meta:
        db_table = 'Cart_item'

class order(models.Model):
    order_id = models.TextField(null=True,blank=True)
    product_id = models.TextField(null=True,blank=True)
    sps_id = models.IntegerField(null=True,blank=True)
    seller_id =  models.TextField(null=True,blank=True)
    ordered_on = models.DateField(auto_now=True)
    user_id = models.TextField(null=True,blank=True)
    colour = models.TextField(null=True,blank=True)
    quantity = models.IntegerField(null=True,blank=True)
    order_price = models.IntegerField(null=True,blank=True)
    reason_for_cancellation = models.TextField(null=True,blank=True)
    reason_for_return = models.TextField(null=True,blank=True)
    order_status =  models.TextField(null=True,blank=True)
    expected_delivery =  models.DateField()
    receiver_name = models.TextField()
    receiver_number = models.TextField()
    receiver_email = models.TextField()
    add_line1 =  models.TextField()
    city = models.TextField()
    state = models.TextField()
    country =  models.TextField()
    pincode = models.TextField()
    landmark = models.TextField()
    payment_mode = models.TextField()
    payment_status = models.TextField()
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

    def __str__(self):
        return f'Order-id:{self.order_id}'

    class Meta:
        db_table = 'Orders'

class cust_address(models.Model):
    user_id = models.TextField(null=True,blank=True)
    receiver_name = models.TextField()
    receiver_number = models.TextField()
    receiver_email = models.TextField()
    add_line1 =  models.TextField()
    city = models.TextField()
    state = models.TextField()
    country =  models.TextField()
    pincode = models.TextField()
    landmark = models.TextField()
    ep1 = models.TextField(null=True,blank=True)
    ep2 = models.TextField(null=True,blank=True)
    ep3 = models.TextField(null=True,blank=True)
    ep4 = models.TextField(null=True,blank=True)
    ep5 = models.TextField(null=True,blank=True)
    ep6 = models.TextField(null=True,blank=True)
    ep7 = models.TextField(null=True,blank=True)
    
    def __str__(self):
        return f'user-id:{self.user_id}-{self.id}'

    class Meta:
        db_table = 'customer_address'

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


class Customised_Product(models.Model):
    product_id = models.TextField()
    image1 = models.BinaryField()
    image2 = models.BinaryField(null=True,blank=True)
    image1_popup1_x = models.TextField()
    image1_popup1_y = models.TextField()
    image1_popup1_width = models.TextField()
    image1_popup1_height = models.TextField()
    image1_popup2_x = models.TextField(null=True,blank=True)
    image1_popup2_y = models.TextField(null=True,blank=True)
    image1_popup2_width = models.TextField(null=True,blank=True)
    image1_popup2_height = models.TextField(null=True,blank=True)
    image2_popup1_x = models.TextField(null=True,blank=True)
    image2_popup1_y = models.TextField(null=True,blank=True)
    image2_popup1_width = models.TextField(null=True,blank=True)
    image2_popup1_height = models.TextField(null=True,blank=True)
    image2_popup2_x = models.TextField(null=True,blank=True)
    image2_popup2_y = models.TextField(null=True,blank=True)
    image2_popup2_width = models.TextField(null=True,blank=True)
    image2_popup2_height = models.TextField(null=True,blank=True)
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

    def __str__(self):
        return f'Customised Product for {self.product_id}'

    class Meta:
        db_table = 'Customised_Product'







