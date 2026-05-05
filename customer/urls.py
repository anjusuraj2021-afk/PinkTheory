
from django.urls import path
from . import views


urlpatterns = [
    path('',views.customer_home_page,name='customer_home_page'),
    path('product/<int:pk>/', views.product_details, name='product_details'),
    path('add_cart',views.add_cart,name='add_cart'),
    path('my_cart_view',views.my_cart_view,name='my_cart_view'),
    path('delete_cart_item/<int:pk>',views.delete_cart_item,name='delete_cart_item'),
    path('update_cart_qty',views.update_cart_qty,name='update_cart_qty'),
    path('payment',views.payment,name='payment'),
    path('create-order/', views.create_order, name='create_order'),
    path('payment_success', views.payment_success, name='payment_success'),
    path('order_summary',views.order_summary,name='order_summary'),






]