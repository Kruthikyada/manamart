from django.urls import path
from . import views

urlpatterns = [

path('administration/', views.administration, name='administration'),
path('adminlogin/',views.admin_login,name='adminlogin'),
path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
path('addemployee/',views.add_employee,name='add_employee'),
path('view_employee/', views.view_employee, name='view_employee'),
path('edit_employee/<int:id>/', views.edit_employee, name='edit_employee'),
path('delete_employee/<int:id>/', views.delete_employee, name='delete_employee'),
path('view_customers/',views.view_customers,name='view_customers'),
path('change_customer_status/<int:id>/',views.change_customer_status,name='change_customer_status'),
path('delete_customer/<int:id>/',views.delete_customer,name='delete_customer')




]