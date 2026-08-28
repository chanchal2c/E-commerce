from django.urls import path
from EcommerceApp.views import *
from EcommerceApp.commerce_views import *


urlpatterns = [
    path('', home_view, name='home_view'),
    path('register/', register_view, name='register_view'),
    path('login/', login_view, name='login_view'),
    path('logout/', logout_view, name='logout_view'),


    path('admin_profile/', admin_profile_view, name='admin_profile_view'),
    path('customer_profile/', customer_profile_view, name='customer_profile_view'),
    path('admin_profile_update/', admin_profile_update_view, name='admin_profile_update_view'),
    path('customer_profile_update/', customer_profile_update_view, name='customer_profile_update_view'),


    path('admin_dashboard/', admin_dashboard_view, name='admin_dashboard_view'),
    path('customer_dashboard/', customer_dashboard_view, name='customer_dashboard_view'),

    path('category_list/', category_list_view, name='category_list_view'),
    path('category_add/', category_add_view, name='category_add_view'),
    path('category_edit/<str:c_id>/', category_edit_view, name='category_edit_view'),
    path('category_delete/<str:c_id>/', category_delete_view, name='category_delete_view'),

    path('product_list/', product_list_view, name='product_list_view'),
    path('product_add/', product_add_view, name='product_add_view'),
    path('product_edit/<str:p_id>/', product_edit_view, name='product_edit_view'),
    path('product_delete/<str:p_id>/', product_delete_view, name='product_delete_view'),


    path('product_detail/<str:p_id>/', product_detail_view, name='product_detail_view'),
    path('order_create/<str:p_id>/', order_create_view, name='order_create_view'),
    path('order_history/', order_history_view, name='order_history_view'),
    path('cancel_order/<str:o_id>/', cancel_order_view, name='cancel_order_view'),
    path('change_order_status/<str:o_id>/', change_order_status, name='change_order_status'),
    path('review_create/<str:p_id>/', review_create_view, name='review_create_view'),
]