from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from EcommerceApp.forms import *


@login_required
def admin_dashboard_view(request):
    user = request.user

    products = ProductModel.objects.filter(created_by=user)[:10]
    product_count = ProductModel.objects.filter(created_by=user).count()
    category_count = CategoryModel.objects.count()
    recent_orders = OrderModel.objects.filter(product__created_by=user)[:10]

    context = {
        'products':products,
        'product_count':product_count,
        'category_count':category_count,
        'recent_orders':recent_orders,
    }

    return render(request, 'admin_dashboard.html', context)



@login_required
def customer_dashboard_view(request):
    user = request.user

    recent_orders = OrderModel.objects.filter(customer=user)[:10]
    order_count = OrderModel.objects.filter(customer=user).count()
    reviews = ReviewModel.objects.filter(customer=user)[:5]

    context = {
        'recent_orders':recent_orders,
        'order_count':order_count,
        'reviews':reviews,
    }

    return render(request, 'customer_dashboard.html', context)



# --- Categories (admin) -----------------------------------------------------

@login_required
def category_list_view(request):
    
    categories = CategoryModel.objects.all()

    context = {
        'categories': categories
    }

    return render(request, 'category_list.html', context)


@login_required
def category_add_view(request):

    form_data = CategoryForm()

    if request.method == 'POST':
        form_data = CategoryForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('category_list_view')

    context = {
        'form': form_data,
        'title': 'Add a Category',
        'btn': 'Add'
    }

    return render(request, 'base_form.html', context)


@login_required
def category_edit_view(request, c_id):

    category = get_object_or_404(CategoryModel, id=c_id)

    form_data = CategoryForm(instance=category)

    if request.method == 'POST':
        form_data = CategoryForm(request.POST, instance=category)
        if form_data.is_valid():
            form_data.save()
            return redirect('category_list_view')

    context = {
        'form': form_data,
        'title': 'Edit Category',
        'btn': 'Edit'
    }

    return render(request, 'base_form.html', context)


@login_required
def category_delete_view(request, c_id):
    category = get_object_or_404(CategoryModel, id=c_id)

    category.delete()

    return redirect('category_list_view')



# --- Products (admin management) --------------------------------------------

@login_required
def product_list_view(request):
    products = ProductModel.objects.filter(created_by=request.user)

    context = {
        'products':products
    }

    return render(request, 'product_list.html', context)


@login_required
def product_add_view(request):

    form_data = ProductForm()

    if request.method == 'POST':
        form_data = ProductForm(request.POST, request.FILES)
        if form_data.is_valid():
            product = form_data.save(commit=False)
            product.created_by = request.user
            product.save()
            return redirect('product_list_view')
        
    context = {
        'form': form_data,
        'title': 'Add a Product',
        'btn': 'Add'
    }

    return render(request, 'base_form.html', context)


@login_required
def product_edit_view(request, p_id):

    product = get_object_or_404(ProductModel, id=p_id)

    form_data = ProductForm(instance=product)

    if request.method == 'POST':
        form_data = ProductForm(request.POST, request.FILES, instance=product)
        if form_data.is_valid():
            form_data.save()
            return redirect('product_list_view')

    context = {
        'form': form_data,
        'title': 'Edit Product',
        'btn': 'Edit'
    }

    return render(request, 'base_form.html', context)


@login_required
def product_delete_view(request, p_id):
    product = get_object_or_404(ProductModel, id=p_id)

    product.delete()

    return redirect('product_list_view')


# --- Product browsing (customer) --------------------------------------------

@login_required
def product_detail_view(request, p_id):
    product = get_object_or_404(ProductModel, id=p_id)
    reviews = product.reviews.all()

    context = {
        'product': product, 
        'reviews': reviews
    }

    return render(request, 'product_detail.html', context)


# --- Ordering (customer) ----------------------------------------------------

@login_required
def order_create_view(request, p_id):

    product = get_object_or_404(ProductModel, id=p_id)
    form_data = OrderForm(initial={'product': product})

    if request.method == 'POST':
        form_data = OrderForm(request.POST, initial={'product': product})
        if form_data.is_valid():
            order = form_data.save(commit=False)
            order.customer = request.user
            order.product = product
            order.save()

            product.stock = product.stock - order.quantity
            product.save()

            return redirect('order_history_view')

    context = {
        'form': form_data,
        'title': 'Order an item',
        'btn': 'Order',
        'product': product,
    }

    return render(request, 'base_form.html', context)


@login_required
def order_history_view(request):

    orders = OrderModel.objects.filter(customer=request.user)

    context = {
        'orders': orders
    }

    return render(request, 'order_history.html', context)


@login_required
def change_order_status(request, o_id):

    order = get_object_or_404(OrderModel, id=o_id)

    form_data = OrderStatusForm(instance=order)

    if request.method == 'POST':
        form_data = OrderStatusForm(request.POST, instance=order)
        if form_data.is_valid():
            order.save()
            return redirect('admin_dashboard_view')

    context = {
        'form': form_data,
        'title': 'Update Order Status',
        'btn': 'Update',
        'order': order,
    }

    return render(request, 'base_form.html', context)


@login_required
def cancel_order_view(request, o_id):
    order = get_object_or_404(OrderModel, id=o_id)

    if request.user != order.customer:
        return redirect('home_view')

    order.product.stock += order.quantity
    order.product.save()
    order.delete()

    return redirect('order_history_view')


@login_required
def review_create_view(request, p_id):

    product = get_object_or_404(ProductModel, pk=p_id)
    existing = ReviewModel.objects.filter(product=product, customer=request.user).first()

    form_data = ReviewForm(instance=existing)

    if request.method == 'POST':
        form_data = ReviewForm(request.POST, instance=existing)
        if form_data.is_valid():
            review = form_data.save(commit=False)
            review.product = product
            review.customer = request.user
            review.save()
            return redirect('product_detail_view', p_id=product.id)


    context = {
        'form': form_data,
        'title': 'Write a review',
        'btn': 'review',
        'product': product
    }

    return render(request, 'base_form.html', context)
        