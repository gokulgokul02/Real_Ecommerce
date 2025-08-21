from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
import json
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth import login
from app.models import Products, Cart, Favourite, Orders, Payment

def home(request):
    return render(request, 'index.html')

def products(request):
    products = Products.objects.all()

    product_category = request.GET.get('category')
    sort = request.GET.get('sort')
    price = request.GET.get('price')

    # Category filter
    if product_category:
        products = products.filter(category=product_category)

    # Price filter
    if price == 'b500':
        products = products.filter(product_price__lt=500)
    elif price == '500-5000':
        products = products.filter(product_price__gte=500, product_price__lte=5000)
    elif price == '5000-10000':
        products = products.filter(product_price__gte=5000, product_price__lte=10000)
    elif price == '10000-20000':
        products = products.filter(product_price__gte=10000, product_price__lte=20000)
    elif price == '20000-30000':
        products = products.filter(product_price__gte=20000, product_price__lte=30000)
    elif price == '30000-40000':
        products = products.filter(product_price__gte=30000, product_price__lte=40000)
    elif price == '40000-50000':
        products = products.filter(product_price__gte=40000, product_price__lte=50000)
    elif price == 'a50000':
        products = products.filter(product_price__gte=50000)

    # Sorting
    if sort == 'lh':
        products = products.order_by('product_price')
    elif sort == 'hl':
        products = products.order_by('-product_price')

    return render(request, 'products.html', {"products": products})



@login_required
def cart(request):
    cart_items = Cart.objects.filter(user=request.user)
    total_price = sum(item.product.product_price * item.quantity for item in cart_items)
    return render(request, 'cart.html', {
        "cart": cart_items,
        "total_price": total_price
    })


@login_required
def favourites(request):
    fav_items = Favourite.objects.filter(user=request.user)
    return render(request, 'favourites.html', {"favourites": fav_items})

@login_required
def add_to_cart(request, id):
    product = get_object_or_404(Products, id=id)
    cart_item, created = Cart.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
       

    return redirect('cart')
from django.contrib import messages

@login_required
def add_to_orders(request):
    cart_items = Cart.objects.filter(user=request.user)
    if not cart_items.exists():
        messages.error(request, "Your cart is empty!")
        return redirect('cart')

    if request.method == "POST":
        address = request.POST.get('address')
        payment_method = request.POST.get('payment_method')

        # Optional payment details (if sent)
        cc_number = request.POST.get('cc_number')
        cc_expiry = request.POST.get('cc_expiry')
        cc_cvv = request.POST.get('cc_cvv')
        upi_id = request.POST.get('upi_id')

        try:
            # Save payment info for each cart item
            for item in cart_items:
                payment = Payment(
                    user=request.user,
                    product=item.product,
                    address=address,
                    payment_method=payment_method
                )

                if payment_method in ['credit_card', 'debit_card']:
                    payment.card_number = cc_number
                    payment.card_expiry = cc_expiry
                    payment.card_cvv = cc_cvv
                elif payment_method == 'upi':
                    payment.upi_id = upi_id

                payment.save()

                # Create order for this item
                Orders.objects.get_or_create(
                    user=request.user,
                    product=item.product,
                    quantity=item.quantity
                )

            # Clear cart after successful order/payment
            cart_items.delete()

            messages.success(request, "Order placed successfully!")
            return redirect('success')

        except Exception as e:
            print("Error processing order/payment:", e)
            messages.error(request, "There was an error processing your order. Please try again.")

    # If GET or error, redirect to payment page
    return redirect('payment')



@login_required
def add_to_favourites(request, id):
    product = get_object_or_404(Products, id=id)
    Favourite.objects.get_or_create(user=request.user, product=product)
    return redirect('favourites')

@login_required
def remove_from_cart(request, id):
    cart_item = get_object_or_404(Cart, id=id, user=request.user)
    cart_item.delete()
    return redirect('cart')

@login_required
def remove_from_favourites(request, id):
    fav_item = get_object_or_404(Favourite, id=id, user=request.user)
    fav_item.delete()
    return redirect('favourites')
@login_required
def orders(request):
    order_items = Orders.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders.html', {"orders": order_items})


@login_required
def payment(request):
    if request.method == "POST":
        address = request.POST.get('address')
        payment_method = request.POST.get('payment_method')
        cart_items = Cart.objects.filter(user=request.user)

        for item in cart_items:
            payment_save = Payment(
                user=request.user,
                product=item.product,
                address=address,
                payment_method=payment_method
            )
            payment_save.save()

        # Optionally clear cart after payment
        # cart_items.delete()

        # Redirect to order success page
        return redirect('orders')  # or another url name

    else:
        cart_items = Cart.objects.filter(user=request.user)
        total_price = sum(item.product.product_price * item.quantity for item in cart_items)

        return render(request, 'payment.html', {
            "cart": cart_items,
            "total_price": total_price
        })

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Automatically log in after registration
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


def payment_form(request):
    if request.method=="POST":
        username=request.POST.get('username')
        print(username)
    return render(request,'payment_form.html')


def success(request):
    return render(request,'order_success.html')

def invoice(request,id):
    invoice_data=get_object_or_404(Orders,id=id)

    total_amount=invoice_data.quantity*invoice_data.product.product_price
    
    return render(request,'invoice.html',{"invoice":invoice_data,"total_amount":total_amount,"payment":payment})

import json
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse

def status(request, id):
    order = get_object_or_404(Orders, id=id)
    status_data = {
        "status": order.status,
    }
    # Convert Python dict to JSON string
    status_json = json.dumps(status_data)
    return render(request, 'status.html', {"status_json": status_json,"order":order})

def admin_dashboard(request):
    users=User.objects.count()
    total_products=Products.objects.count()
    total_orders=Orders.objects.count()
    return render(request, 'overview.html',{"total_products":total_products,"total_orders":total_orders,"total_users":users})



def admin_orders(request):
    order_data=Orders.objects.all()
    return render(request,'admin_orders.html',{"orders":order_data})

def update_form(request,id):
    orders_d=get_object_or_404(Orders,id=id)
    return render(request,'update_form.html',{"order":orders_d})

def update_order(request,id):
    orders_update=get_object_or_404(Orders,id=id)
    if request.method=='POST':
      orders_update.status=request.POST.get("status")

    orders_update.save()

    
    return redirect('admin_orders')

def add_product(request):
    if request.method=='POST':
        product_name=request.POST.get("product_name")
        product_price=request.POST.get("product_price")
        product_description=request.POST.get("product_description")
        category=request.POST.get("product_category")
        product_image=request.FILES.get("product_image")
        product_stock=request.POST.get("product_stock")
        prod=Products(product_name=product_name,product_price=product_price,product_description=product_description,category=category,product_image=product_image,product_stock=product_stock)
        prod.save()
       
    return render(request,'add_product.html')
def admin_products(request):
    admin_products=Products.objects.all()
    return render(request,'admin_products.html',{"products":admin_products})

def delete_product(request,id):
    prod_data=get_object_or_404(Products,id=id)
    prod_data.delete()
    return redirect('admin_products')

def delete_order(request,id):
    order_data=get_object_or_404(Orders,id=id)
    order_data.delete()
    return redirect('admin_orders')


def overview(request):
    users=User.objects.count()
    total_products=Products.objects.count()
    total_orders=Orders.objects.count()
    return render(request, 'overview.html',{"total_products":total_products,"total_orders":total_orders,"total_users":users})

def user_details(request):
    users=User.objects.all()
    return render(request,'user_details.html',{"users":users})

def delete_user(request,id):
    del_user=get_object_or_404(User,id=id)
    del_user.delete()
    return redirect('user_details')

def view_user_order(request, id):
    user = get_object_or_404(User, id=id)
    
    orders = Orders.objects.filter(user=user)
    
    return render(request, 'view_user_order.html', {"orders": orders, "user": user})


def add_user(request):
    return render(request, 'add_user.html')

def cancel_order(request, id):
    cancel = get_object_or_404(Orders, id=id)
    if request.method == 'POST':
        cancel.status = request.POST.get("status")   
        print(cancel.status)                        
        cancel.save()
    return redirect('orders')

