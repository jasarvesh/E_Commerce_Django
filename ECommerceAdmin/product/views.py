from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import category_of_product,type_of_product

def home(request):
    return render(request,'home.html')

def product_category_view(request):
    # Handle Delete
    if request.method == 'POST' and 'delete' in request.POST:
        category_id = request.POST.get('delete')
        category = get_object_or_404(category_of_product, id=category_id)
        category.delete()
        messages.success(request, "Category deleted successfully.")
        return redirect('product_category')

    # Handle Add or Update
    if request.method == 'POST' and 'category' in request.POST:
        category_name = request.POST.get('category').strip()
        editing_id = request.POST.get('editing_id')

        if editing_id:
            # Update existing category
            category = get_object_or_404(category_of_product, id=editing_id)
            category.category_name = category_name
            category.save()
            messages.success(request, "Category updated successfully.")
        else:
            # Add new category
            category_of_product.objects.create(category_name=category_name)
            messages.success(request, "Category added successfully.")
        return redirect('product_category')

    # Handle Edit (GET)
    editing_category = None
    if request.GET.get('edit'):
        edit_id = request.GET.get('edit')
        editing_category = get_object_or_404(category_of_product, id=edit_id)

    # Fetch all categories
    categories = category_of_product.objects.all().order_by('id')

    return render(request, 'product/add_product_category.html', {
        'category': categories,
        'question': editing_category  # Reusing the 'question' variable in the template context
    })

def product_type_view(request):
    # Handle Delete
    if request.method == 'POST' and 'delete' in request.POST:
        type_id = request.POST.get('delete')
        product_type = get_object_or_404(type_of_product, id=type_id)
        product_type.delete()
        messages.success(request, "Type deleted successfully.")
        return redirect('product_type')

    # Handle Add or Update
    if request.method == 'POST' and 'type' in request.POST:
        type_name = request.POST.get('type').strip()
        editing_id = request.POST.get('editing_id')

        if editing_id:
            # Update existing type
            product_type = get_object_or_404(type_of_product, id=editing_id)
            product_type.type_name = type_name
            product_type.save()
            messages.success(request, "Type updated successfully.")
        else:
            # Add new type
            type_of_product.objects.create(type_name=type_name)
            messages.success(request, "Type added successfully.")
        return redirect('product_type')

    # Handle Edit (GET)
    editing_type = None
    if request.GET.get('edit'):
        edit_id = request.GET.get('edit')
        editing_type = get_object_or_404(type_of_product, id=edit_id)

    # Fetch all types
    all_types = type_of_product.objects.all().order_by('id')

    return render(request, 'product/add_product_type.html', {
        'type': all_types,
        'question': editing_type  # reused in template
    })