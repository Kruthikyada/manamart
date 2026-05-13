from django.shortcuts import render, redirect
from django.contrib import messages
from datetime import datetime
from decimal import Decimal
from django.db import transaction

from employeeapp.models import Product
from adminapp.models import Customer
from customerapp.models import Cart, Bank, Transaction, Order


# ================= DASHBOARD =================

def customer_dashboard(request):
    search = request.GET.get('search')

    if search:
        products = Product.objects.filter(product_name__icontains=search)
    else:
        products = Product.objects.all().order_by('-created_date')

    return render(request, 'customer_dashboard.html', {'products': products})


# ================= LOGIN =================

def customer_login(request):
    next_url = request.GET.get('next')

    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = Customer.objects.get(email=email, password=password)

            request.session['customer_id'] = user.id
            request.session['customer_name'] = user.name

            if next_url:
                return redirect(next_url)

            return redirect('customer_dashboard')

        except Customer.DoesNotExist:
            messages.error(request, "Invalid credentials")

    return render(request, 'customer_login.html')


# ================= REGISTER =================

def customer_register(request):
    if request.method == "POST":
        Customer.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            password=request.POST.get('password')
        )
        return redirect('customer_login')

    return render(request, 'customer_register.html')


# ================= PRODUCT DETAILS =================

def product_details(request, product_code):
    if not request.session.get('customer_id'):
        return redirect(f'/login/?next=/product/{product_code}/')

    product = Product.objects.get(product_code=product_code)
    return render(request, 'add_to_cart.html', {'product': product})


# ================= ADD TO CART =================

def save_to_cart(request, product_code):
    if not request.session.get('customer_id'):
        return redirect(f'/login/?next=/product/{product_code}/')

    customer = Customer.objects.get(id=request.session['customer_id'])
    product = Product.objects.get(product_code=product_code)

    cart_item = Cart.objects.filter(customer=customer, product=product).first()

    if cart_item:
        cart_item.quantity += 1
        cart_item.save()
    else:
        Cart.objects.create(
            customer=customer,
            product=product,
            quantity=1
        )

    return redirect('view_cart')


# ================= VIEW CART =================

def view_cart(request):
    if not request.session.get('customer_id'):
        return redirect('/login/?next=/cart/')

    customer = Customer.objects.get(id=request.session['customer_id'])
    cart_items = Cart.objects.filter(customer=customer)

    total = 0
    for item in cart_items:
        item.total_price = item.product.cost * item.quantity
        total += item.total_price

    return render(request, 'view_cart.html', {
        'cart_items': cart_items,
        'total': total
    })


# ================= REMOVE FROM CART =================

def remove_from_cart(request, id):
    if not request.session.get('customer_id'):
        return redirect('/login/')

    cart_item = Cart.objects.get(id=id)
    cart_item.delete()

    return redirect('view_cart')


# ================= LOGOUT =================

def customer_logout(request):
    request.session.flush()
    return redirect('customer_dashboard')


# ================= CHECKOUT =================

def checkout(request):
    if not request.session.get('customer_id'):
        return redirect('/login/?next=/cart/')

    customer = Customer.objects.get(id=request.session['customer_id'])
    cart_items = Cart.objects.filter(customer=customer)

    total = 0
    for item in cart_items:
        total += item.product.cost * item.quantity

    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'total': total
    })


# ================= PROCESS PAYMENT =================

def process_payment(request):

    if not request.session.get('customer_id'):
        return redirect('customer_login')

    if request.method == "POST":

        from datetime import datetime
        from decimal import Decimal
        from django.db import transaction

        try:
            account_no = request.POST.get('account_no').strip()
            cvv = request.POST.get('cvv')
            card_type = request.POST.get('card_type')
            expiry_input = request.POST.get('expiry_date')

            expiry = datetime.strptime(expiry_input, "%Y-%m").date()

        except Exception:
            return render(request, 'payment_failed.html', {
                'msg': 'Invalid input format'
            })

        customer = Customer.objects.get(id=request.session['customer_id'])
        cart_items = Cart.objects.filter(customer=customer)

        total = Decimal(0)
        for item in cart_items:
            total += item.product.cost * item.quantity

        company_account_no = "9999999999"

        try:
            with transaction.atomic():

                # 🔥 STEP 1: Get account
                user_bank = Bank.objects.filter(account_no=account_no).first()

                if not user_bank:
                    return render(request, 'payment_failed.html', {
                        'msg': 'Account not found'
                    })

                # 🔍 DEBUG PRINTS (VERY IMPORTANT)
                print("====== DEBUG START ======")
                print("DB VALUES:", user_bank.account_no, user_bank.cvv, user_bank.card_type, user_bank.expiry_date)
                print("INPUT VALUES:", account_no, cvv, card_type, expiry)
                print("=========================")

                # ✅ CVV check
                if str(user_bank.cvv).strip() != str(cvv).strip():
                    return render(request, 'payment_failed.html', {
                        'msg': 'Invalid CVV'
                    })

                # ✅ Card type check
                db_card = user_bank.card_type.strip().lower()

                # convert DB "debit card" → "debit"
                if "debit" in db_card:
                    db_card = "debit"
                elif "credit" in db_card:
                    db_card = "credit"

                if db_card != card_type.strip().lower():
                    return render(request, 'payment_failed.html', {
                        'msg': 'Invalid Card Type'
                    })

                # ✅ Expiry check (ONLY year & month)
                # ✅ FINAL CORRECT EXPIRY CHECK
                if (user_bank.expiry_date.year != expiry.year or 
                    user_bank.expiry_date.month != expiry.month):
                    
                    return render(request, 'payment_failed.html', {
                        'msg': 'Invalid Expiry Date'
                    })

                # ✅ Balance check
                if user_bank.balance < total:
                    return render(request, 'payment_failed.html', {
                        'msg': 'Insufficient Balance'
                    })

                # ✅ Deduct money
                user_bank.balance -= total
                user_bank.save()

                # ✅ Add to company
                company_bank = Bank.objects.get(account_no=company_account_no)
                company_bank.balance += total
                company_bank.save()

                # ✅ Save transaction
                Transaction.objects.create(
                    from_account=account_no,
                    to_account=company_account_no,
                    amount=total
                )

                # ✅ Create orders
                for item in cart_items:
                    Order.objects.create(
                        customer=customer,
                        product=item.product,
                        quantity=item.quantity,
                        total_price=item.product.cost * item.quantity
                    )

                # ✅ Clear cart
                cart_items.delete()

            return render(request, 'payment_success.html')

        except Exception as e:
            return render(request, 'payment_failed.html', {
                'msg': str(e)
            })

    return redirect('checkout')

# ================= VIEW ORDERS =================

def view_orders(request):
    customer = Customer.objects.get(id=request.session['customer_id'])
    orders = Order.objects.filter(customer=customer)

    return render(request, 'view_orders.html', {'orders': orders})
def cancel_order(request, id):

    if not request.session.get('customer_id'):
        return redirect('customer_login')

    try:
        order = Order.objects.get(id=id)

        # Only allow cancel if still placed
        if order.status == "Placed":
            order.status = "Cancelled"
            order.save()

        return redirect('view_orders')

    except Order.DoesNotExist:
        return redirect('view_orders')