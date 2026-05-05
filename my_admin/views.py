from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth import logout
from .models import *



def main_index(request):
    return render(request,'main_index.html')


def user_register(request):
    if request.method == 'POST':

        first_name = request.POST.get('first_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        alt_number = request.POST.get('alt_number')
        address = request.POST.get('address')
        city = request.POST.get('city')
        pincode = request.POST.get('pincode')
        user_id = request.POST.get('user_id')#mridhul
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # check user is name already existing
        user = User.objects.filter(username=user_id)

        if user:
            messages.success(request, 'Username already exists')
            return render(request, 'register.html')

        if  password != confirm_password:
            messages.success(request, 'Password does not match')
            return render(request,'register.html')
        else:

            user = User.objects.create_user(
                username=user_id,
                email=email,
                password=password,
                first_name=first_name
            )

            CustomerProfile.objects.create(
                user=user,
                phone_number=phone_number,
                alt_number=alt_number,
                address=address,
                city=city,
                pincode=pincode

            )
            messages.success(request, 'User created successfully')
            return redirect('user_login')

    return render(request,'register.html')



def user_login(request):

    if request.method == 'POST':

         user_name = request.POST.get('username')

         password = request.POST.get('password')


         user = authenticate(request, username=user_name, password=password)

         if user is not None:
             login(request, user)
             if user.is_superuser:
                 return redirect('admin_dashboard')
             else:
                 return redirect('customer_home_page')
         else:
             messages.error(request, 'Username or password is incorrect')
             return render(request, 'login.html')


    return render(request, 'login.html')



def admin_dashboard(request):
    customer = CustomerProfile.objects.all().count()
    user =User.objects.get(id=request.user.id)
    messages.success(request, 'User is now logged in')
    context={
        'customer':customer,
        'user':user,
    }
    return render(request,'admin_home_page.html',context)


def about(request):
    context={
        'name':'pink_theory',
        'year':2026,
        'location':'kochi'
    }
    return render(request,'about.html',context)


def user_logout(request):
    logout(request)
    return redirect('main_index')




def customer_dashboard(request):
    customer = CustomerProfile.objects.all()


    return render(request,'customer_dashboard.html',{'customer':customer})


##---------------------------------product-section-----------------------------------

def products(request):
    dress = Dress.objects.all()

    return render(request,'products.html',{'dress':dress})


def add_products(request):
    if request.method == 'POST':

        product_name = request.POST.get('product_name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        size=request.POST.get('size')
        image = request.FILES.get('image')

        product = Dress()

        product.product_name = product_name
        product.description = description
        product.price = price
        product.size = size
        product.image = image

        product.save()
        messages.success(request, 'Product added successfully')
        return redirect('products')


    return render(request,'add_products.html')


def edit_products(request, pk):
    product = Dress.objects.get(id=pk)

    if request.method == 'POST':
        product.product_name = request.POST.get('product_name')
        product.price = request.POST.get('price')
        product.description = request.POST.get('description')


        if request.FILES.get('image'):
            product.image = request.FILES.get('image')

        product.save()

        return redirect('products')

    return render(request, 'edit_products.html', {'product': product})



def delete_product(request,pk):

    product = Dress.objects.get(id=pk)
    product.delete()
    messages.success(request, 'Product deleted successfully')
    return redirect('products')







