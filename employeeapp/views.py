from django.shortcuts import render,redirect,get_object_or_404
from adminapp.models import Employee
from django.contrib import messages
from .models import Product

def employee_login(request):

    if request.method == "POST":

        email = request.POST.get('email')
        password = request.POST.get('password')

        try:

            employee = Employee.objects.get(email=email,password=password,status="Active")

            request.session['employee_id'] = employee.id
            request.session['employee_name'] = employee.name

            return redirect('employee_dashboard')

        except Employee.DoesNotExist:

            messages.error(request,"Invalid Email or Password")

    return render(request,'employee_login.html')
def employee_dashboard(request):

    if not request.session.get('employee_id'):
        return redirect('employee_login')

    return render(request,'employee_dashboard.html')



def employee_profile(request):

    if not request.session.get('employee_id'):
        return redirect('employee_login')

    emp_id = request.session['employee_id']

    employee = Employee.objects.get(id=emp_id)

    if request.method == "POST":

        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        if employee.password != current_password:

            messages.error(request,"Current password is incorrect")

        elif new_password != confirm_password:

            messages.error(request,"New passwords do not match")

        else:

            employee.password = new_password
            employee.save()

            messages.success(request,"Password updated successfully")

    return render(request,'employee_profile.html')



def add_product(request):

    if not request.session.get('employee_id'):
        return redirect('employee_login')

    if request.method == "POST":

        emp = Employee.objects.get(id=request.session['employee_id'])

        Product.objects.create(

            product_code = request.POST.get('product_code'),

            employee = emp,

            category = request.POST.get('category'),

            product_name = request.POST.get('product_name'),

            description = request.POST.get('description'),

            cost = request.POST.get('cost'),

            discount = request.POST.get('discount'),

            quantity = request.POST.get('quantity'),

            product_pic1 = request.FILES.get('product_pic1'),
            product_pic2 = request.FILES.get('product_pic2'),
            product_pic3 = request.FILES.get('product_pic3'),
            product_pic4 = request.FILES.get('product_pic4'),
            product_pic5 = request.FILES.get('product_pic5'),
            product_pic6 = request.FILES.get('product_pic6'),
            product_pic7 = request.FILES.get('product_pic7'),
            product_pic8 = request.FILES.get('product_pic8'),
            product_pic9 = request.FILES.get('product_pic9'),
            product_pic10 = request.FILES.get('product_pic10'),

            status = request.POST.get('status')

        )

        return redirect('add_product')

    return render(request,'add_product.html')



def view_products(request):

    products = Product.objects.all().order_by('-created_date')

    return render(request,'view_products.html',{'products':products})


def delete_product(request,code):

    product = get_object_or_404(Product,product_code=code)

    product.delete()

    return redirect('view_products')


def edit_product(request,product_code):

    product = get_object_or_404(Product,product_code=product_code)

    if request.method == "POST":

        product.category = request.POST.get('category')
        product.product_name = request.POST.get('product_name')
        product.description = request.POST.get('description')
        product.cost = request.POST.get('cost')
        product.discount = request.POST.get('discount')
        product.quantity = request.POST.get('quantity')
        product.status = request.POST.get('status')

        if request.FILES.get('product_pic1'):
            product.product_pic1 = request.FILES.get('product_pic1')

        product.save()

        return redirect('view_products')

    return render(request,'edit_product.html',{'product':product})
from customerapp.models import Order

def manage_orders(request):

    orders = Order.objects.all().order_by('-created_date')

    return render(request, 'manage_orders.html', {'orders': orders})


def update_order(request, id):

    if request.method == "POST":

        status = request.POST.get('status')

        order = Order.objects.get(id=id)
        order.status = status
        order.save()

    return redirect('manage_orders')