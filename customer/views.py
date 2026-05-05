from django.shortcuts import render,redirect
from my_admin.models import Dress
from .models import *
from django.contrib import messages
from django.http import JsonResponse
import json
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from my_admin.models import CustomerProfile
import razorpay
from django.conf import settings
from django.core.mail import send_mail



def customer_home_page(request):
    dress = Dress.objects.all()

    return render(request, 'Customer_home_page.html', {'dress': dress})



def product_details(request, pk):
    product = Dress.objects.get(id=pk)
    return render(request, 'product_details.html', {'product': product})



def add_cart(request):
    if request.method == 'POST':
        product_id = request.POST.get('product_id')

        qty = int(request.POST.get('qty'))
        product = Dress.objects.get(id=product_id)

        if CustomerCart.objects.filter(user=request.user,product=product).exists():
            messages.error(request,'This product already in your cart.')
            return redirect('customer_home_page')

        CustomerCart.objects.create(
            user=request.user,
            product=product,
            quantity=qty,
            price=product.price*qty
        )

        return redirect('customer_home_page')
    else:
        return redirect('customer_home_page')






def my_cart_view(request):
    my_cart = CustomerCart.objects.filter(user=request.user)
    cart_total = sum(item.price for item in my_cart)
    tax = int(cart_total) * 0.05
    total_qty = sum(item.quantity for item in my_cart)
    total_product = my_cart.count()

    request.session['cart_total'] = float(cart_total)
    request.session['total_qty'] = total_qty
    request.session['total_product'] = total_product




    return render(request,'cart.html',{'my_cart':my_cart,
                                               'cart_total':cart_total,
                                               'tax':tax,})


def delete_cart_item(request,pk):
    cart = CustomerCart.objects.get(id=pk)
    cart.delete()
    messages.success(request,'Successfully deleted from cart')
    return redirect('my_cart_view')


def update_cart_qty(request):
    data = json.loads(request.body)
    item_id = data.get('cart_item_id')
    new_qty = data.get('quantity')

    # 1. Update the item
    cart_item = CustomerCart.objects.get(id=item_id)
    cart_item.quantity = new_qty
    cart_item.save()

    # 2. Recalculate totals
    # This logic must match how you calculate 'cart_total' in your cart view
    user_cart =CustomerCart.objects.filter(user=request.user)
    new_cart_total = sum(item.product.price * item.quantity for item in user_cart)

    total_qty = sum(item.quantity for item in user_cart)



    request.session['cart_total'] = float(new_cart_total)

    request.session['total_qty'] = total_qty

    request.session['total_product'] = user_cart.count()


    return JsonResponse({
        'status': 'success',
        'quantity': cart_item.quantity,
        'cart_total': float(new_cart_total),  # Ensure this is a float/number
    })



def payment(request):

    grand_total = request.session.get('cart_total')
    quantity = request.session.get('total_qty')
    total_product = request.session.get('total_product')

    profile=CustomerProfile.objects.get(user=request.user)




    context = {
        'grand_total': grand_total,
        'quantity': quantity,
        'total_product': total_product,
        'profile': profile,
    }

    return render(request,'payment.html',context)



def create_order(request):
    if request.method == "POST":

        amount = int(request.session.get('cart_total')) * 100  # convert to paise

        client = razorpay.Client(
            auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
        )

        order = client.order.create({
            "amount": amount,
            "currency": "INR",
            "payment_capture": 1
        })


        return JsonResponse({
            "key": settings.RAZORPAY_KEY_ID,
            "amount": amount,
            "order_id": order["id"]
        })





def payment_success(request):

    my_cart = CustomerCart.objects.filter(user=request.user)
    grand_total = request.session.get('cart_total')
    customer_details = CustomerProfile.objects.get(user=request.user)

    customer_order = CustomerOrder.objects.create(
        user = request.user,
        grand_total = grand_total,
        payment_status = 'Approved',

    )

    for item in my_cart:
        CustomerOrderProduct.objects.create(
            customer_order = customer_order,
            product = item.product,
            quantity = item.quantity,
            price = item.price,


        )


    # email send
    order_summary = ""
    for item in my_cart:
        order_summary += f"\n- {item.product.product_name} (Qty: {item.quantity}) - ₹{item.product.price}"

    subject = "Order Confirmation"

    message = f'''
            Hi {request.user.first_name},
            
            Thank you for your order! 🎉
            
            Your order has been successfully placed. Here are the details:
            
            
            
            Order Summary:
            {order_summary}
            
            Total Amount: ₹{grand_total}
            
            Delivery Address:
            {customer_details.address}
            
            Your order will be delivered within 3–5 business days.
            
            Thank you for shopping with us!
            '''

    sender = settings.EMAIL_HOST_USER
    recipient = ['anjusuraj2021@gmail.com']

    try:
        send_mail(subject, message, sender, recipient)
    except Exception as e:
        print(e)

    my_cart.delete()
    del request.session['cart_total']
    del request.session['total_qty']
    del request.session['total_product']
    return redirect('order_summary')


def order_summary(request):
    customer_order = CustomerOrder.objects.filter(user=request.user).order_by("-id")
    return render(request,'order_summary.html',{'customer_order':customer_order})



