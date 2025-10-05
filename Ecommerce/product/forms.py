from random import choice, choices
from django import forms
from .models import *

def product_category_choices():
    options = []
    product = category_of_product.objects.all()
    for i in product:
        options.append((i.category_name,i.category_name))
    return options

def product_type_choices():
    options = []
    product = type_of_product.objects.all()
    for i in product:
        options.append((i.type_name,i.type_name))
    return options

class product_form(forms.ModelForm):
    class Meta:
        model = product
        exclude = ['product_id','posted_by_id','product_image1','product_image2',
                    'product_image3','product_image4',
                    'product_image5','product_image6',
                    'product_image7','product_image8',
                    'product_image9','product_image10','product_supplier_info','product_view_count','product_contact_info','product_average_review_rate'
                    'product_no_of_purchase','product_no_of_returns','ep1','ep2','ep3','ep4','ep5','ep6','ep7','ep8','ep9','ep10','ep11'
                    ,'ep12','ep13','ep14','ep15','ep16','ep17','ep18','ep19','ep20']

        widgets = {
            'product_name': forms.TextInput(attrs={'class': 'form-control'}),
            'product_description': forms.TextInput(attrs={'class': 'form-control'}),
            'product_material': forms.TextInput(attrs={'class': 'form-control'}),
            'product_net_quantity': forms.TextInput(attrs={'class': 'form-control'}),
            'product_colour': forms.TextInput(attrs={'class': 'form-control'}),
            'product_category': forms.Select(choices=product_category_choices(),attrs={'class': 'form-control'}),
            'product_type': forms.Select(choices=product_type_choices(),attrs={'class': 'form-control'}),
            'product_breadth': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'product_length': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'product_height': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'product_weight': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'product_country_of_origin': forms.TextInput(attrs={'class': 'form-control'}),
            'product_manufacturer_info': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'product_importer_info': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'product_packer_info': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
           

        }

class buy_cart_form(forms.ModelForm):
    class Meta:
        model = order
        exclude = ['order_id','product_id','sps_id','seller_id','ordered_on','user_id','colour','quantity',
                   'order_status','expected_delivery','payment_status','order_price',
                   'ep1','ep2','ep3','ep4','ep5','ep6','ep7','ep8','ep9','ep10',
                   'ep11','ep12','ep13','ep14','ep15','ep16','ep17','ep18','ep19','ep20']

        widgets = {
            'receiver_name': forms.TextInput(attrs={'class': 'form-control'}),
            'receiver_number': forms.TextInput(attrs={'class': 'form-control'}),
            'receiver_email': forms.TextInput(attrs={'class': 'form-control'}),
            'add_line1': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'state': forms.TextInput(attrs={'class': 'form-control'}),
            'country': forms.TextInput(attrs={'class': 'form-control'}),
            'pincode': forms.TextInput(attrs={'class': 'form-control'}),
            'landmark': forms.TextInput(attrs={'class': 'form-control'}),
            'payment_mode': forms.Select(choices=[("Cash on Delivery","Cash on Delivery"),('Other Methods','Other Methods')],attrs={'class': 'form-control', 'rows': 3}),
            
           

        }

class add_address_form(forms.ModelForm):
    class Meta:
        model = cust_address
        exclude = ['user_id','ep1','ep2','ep3','ep4','ep5','ep6','ep7']
        widgets = {
            'receiver_name': forms.TextInput(attrs={'class': 'form-control'}),
            'receiver_number': forms.TextInput(attrs={'class': 'form-control'}),
            'receiver_email': forms.TextInput(attrs={'class': 'form-control'}),
            'add_line1': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'state': forms.TextInput(attrs={'class': 'form-control'}),
            'country': forms.TextInput(attrs={'class': 'form-control'}),
            'pincode': forms.TextInput(attrs={'class': 'form-control'}),
            'landmark': forms.TextInput(attrs={'class': 'form-control'}),  
        }