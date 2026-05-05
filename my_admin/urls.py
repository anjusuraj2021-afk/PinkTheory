
from django.urls import path
from . import views


urlpatterns = [
    path('',views.main_index,name='main_index'),
    path('user_register',views.user_register,name='user_register'),
    path('login',views.user_login,name='user_login'),
    path('about',views.about,name='about'),
    path('admin_dashboard',views.admin_dashboard,name='admin_dashboard'),
    path('logout/', views.user_logout, name='logout'),
    path('customer/details',views.customer_dashboard,name='customer_dashboard'),

    # ----------------------------product---------------------------
    path('products',views.products,name='products'),
    path('add_products',views.add_products,name='add_products'),
    path('edit_products/<int:pk>',views.edit_products,name='edit_products'),
    path('delete_products/<int:pk>',views.delete_product,name='delete_products'),

]