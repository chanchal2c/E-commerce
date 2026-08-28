from django.shortcuts import render, redirect
from django.db.models import Q, query
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from EcommerceApp.forms import *

# Create your views here.

def home_view(request):

    all_product = ProductModel.objects.all()
    all_categories = CategoryModel.objects.all()

    search_query = request.GET.get('search_item')
    filter_query = request.GET.get('filter_item')

    if search_query: 
        all_product = ProductModel.objects.filter(
            Q(name__icontains = search_query) | Q(description__icontains = search_query)
        )

    elif filter_query:
        all_product = ProductModel.objects.filter(category_id=filter_query)
   
    context = {
        'all_product': all_product,
        'all_categories': all_categories,
    }

    return render(request, 'home.html', context)


def register_view(request):

    form_data = RegisterForm()

    if request.method == 'POST':
        form_data = RegisterForm(request.POST)
        if form_data.is_valid():
            user_data = form_data.save()

            login(request, user_data)

            if user_data.user_type == 'admin':
                return redirect('admin_profile_view')
            else:
                return redirect('customer_profile_view')
            
    context = {
        'form': form_data,
        'title': 'Register Account',
        'btn': 'Register'
    }

    return render(request, 'base_form.html', context)


def login_view(request):

    form_data = LoginForm()

    if request.method == 'POST':
        form_data = LoginForm(request, data = request.POST)
        if form_data.is_valid():
            user_data = form_data.get_user()
            login(request, user_data)
            return redirect('home_view')
            
    context = {
        'form': form_data,
        'title': 'Login Account',
        'btn': 'Login'
    }

    return render(request, 'base_form.html', context)


def logout_view(request): 

    logout(request)

    return redirect('login_view')


@login_required
def admin_profile_view(request):

    try:
        user_data = AdminProfile.objects.get(user=request.user)
    except:
        user_data = AdminProfile.objects.create(user=request.user)

    context = {
        'user_data' : user_data,
    }

    return render(request, 'admin_profile.html', context)


@login_required
def customer_profile_view(request):

    try:
        user_data = CustomerProfile.objects.get(user=request.user)
    except:
        user_data = CustomerProfile.objects.create(user=request.user)

    context = {
        'user_data' : user_data,
    }

    return render(request, 'customer_profile.html', context)


def admin_profile_update_view(request):

    if request.user.user_type == 'admin':

        user_data = AdminProfile.objects.get(user=request.user)

        form_data = AdminForm(instance=user_data)
        
        if request.method == 'POST':
            form_data = AdminForm(request.POST, instance=user_data)
            if form_data.is_valid():
                form_data.save()
                return redirect('admin_profile_view')

        context = {
            'form' : form_data,
            'title':"Admin Profile update",
            'btn':"update",
        }

        return render(request, 'base_form.html', context)

    
def customer_profile_update_view(request):   
    if request.user.user_type == 'customer':

        user_data = CustomerProfile.objects.get(user=request.user)

        form_data = CustomerForm(instance=user_data)
        
        if request.method == 'POST':
            form_data = CustomerForm(request.POST, instance=user_data)
            if form_data.is_valid():
                form_data.save()
                return redirect('customer_profile_view')

        context = {
            'form' : form_data,
            'title':"Customer Profile update",
            'btn':"update",
        }
        return render(request, 'base_form.html', context)