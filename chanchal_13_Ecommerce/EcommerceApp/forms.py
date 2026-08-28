from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from EcommerceApp.models import *

class RegisterForm(UserCreationForm):
    class Meta:
        model = AuthUser
        fields = ['username', 'display_name', 'email', 'user_type', 'password1', 'password2']


class LoginForm(AuthenticationForm):
    pass


class AdminForm(forms.ModelForm):
    class Meta:
        model = AdminProfile
        fields = '__all__'
        exclude = ['user']


class CustomerForm(forms.ModelForm):
    class Meta:
        model = CustomerProfile
        fields = '__all__'
        exclude = ['user']


class CategoryForm(forms.ModelForm):
    class Meta:
        model = CategoryModel
        fields = '__all__'


class ProductForm(forms.ModelForm):

    class Meta:
        model = ProductModel
        fields = '__all__'
        exclude = ['created_by', 'created_at']


class OrderForm(forms.ModelForm):

    class Meta:
        model = OrderModel
        fields = '__all__'
        exclude = ['order_date', 'payment_status', 'customer']


class OrderStatusForm(forms.ModelForm):
    class Meta:
        model = OrderModel
        fields = ['payment_status']


class ReviewForm(forms.ModelForm):

    class Meta:
        model = ReviewModel
        fields = ('review', 'rating',)