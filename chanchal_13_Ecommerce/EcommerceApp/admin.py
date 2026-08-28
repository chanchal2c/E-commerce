from django.contrib import admin
from EcommerceApp.models import *

# Register your models here.

admin.site.register([AuthUser, AdminProfile, CustomerProfile, CategoryModel, ProductModel, OrderModel, ReviewModel])