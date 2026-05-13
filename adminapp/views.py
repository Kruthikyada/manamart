from django.shortcuts import render,redirect,get_object_or_404
from .models import Admin,Employee,Customer 
from django.contrib import messages


def administration(request):
    return render(request,'administration.html')

def admin_login(request):

    if request.method == "POST":

        email = request.POST['email']
        password = request.POST['password']

        try:
            admin = Admin.objects.get(email=email,password=password)

            request.session['admin_id'] = admin.id
            request.session['admin_name'] = admin.name

            return redirect('admin_dashboard')

        except Admin.DoesNotExist:
            messages.error(request,"Invalid Email or Password")

    return render(request,'admin_login.html')
def admin_dashboard(request):

    if not request.session.get('admin_id'):
        return redirect('adminlogin')

    return render(request,'admin_dashboard.html')
def add_employee(request):

    if request.method == "POST":

        name = request.POST['name']
        gender = request.POST['gender']
        address = request.POST['address']
        mobile = request.POST['mobile']
        email = request.POST['email']
        designation = request.POST['designation']
        salary = request.POST['salary']
        status = request.POST['status']
        password = request.POST['password']
        employee_image = request.FILES.get('employee_image')
        date_of_join = request.POST.get('date_of_join')

        Employee.objects.create(

            name=name,
            gender=gender,
            address=address,
            mobile=mobile,
            email=email,
            designation=designation,
            salary=salary,
            status=status,
            password=password,
            employee_image=employee_image,
            date_of_join=date_of_join,

        )

        messages.success(request,"Employee Added Successfully")

        return redirect('add_employee')

    return render(request,'add_employee.html')
def view_employee(request):

    employees = Employee.objects.all()

    
    return render(request,'view_employee.html',{'employees':employees})



def edit_employee(request, id):

    emp = get_object_or_404(Employee, id=id)

    if request.method == "POST":

        emp.name = request.POST.get('name')
        emp.gender = request.POST.get('gender')
        emp.address = request.POST.get('address')
        emp.mobile = request.POST.get('mobile')
        emp.email = request.POST.get('email')
        emp.designation = request.POST.get('designation')
        emp.salary = request.POST.get('salary')
        emp.status = request.POST.get('status')
        emp.password = request.POST.get('password')
        emp.date_of_join = request.POST.get('date_of_join')

        if request.FILES.get('employee_image'):
            emp.employee_image = request.FILES.get('employee_image')

        emp.save()

        return redirect('view_employee')

    return render(request, 'edit_employee.html', {'emp': emp})



def delete_employee(request,id):

    emp = Employee.objects.get(id=id)
    emp.delete()

    return redirect('view_employee')
def view_customers(request):

    customers = Customer.objects.all()

    return render(request,'view_customers.html',{'customers':customers})


def change_customer_status(request,id):

    customer = get_object_or_404(Customer,id=id)

    if customer.status == "Active":
        customer.status = "Inactive"
    else:
        customer.status = "Active"

    customer.save()

    return redirect('view_customers')


def delete_customer(request,id):

    customer = get_object_or_404(Customer,id=id)
    customer.delete()

    return redirect('view_customers')