from django.urls import path
from . import views

urlpatterns = [

    path('employee_login/',views.employee_login,name='employee_login'),
    path('dashboard/',views.employee_dashboard,name='employee_dashboard'),
    path('profile/',views.employee_profile,name='employee_profile'),
    path('add_product/',views.add_product,name='add_product'),
    path('view_products/',views.view_products,name='view_products'),
    path('edit_product/<str:product_code>/',views.edit_product,name='edit_product'),
    path('delete_product/<str:product_code>/',views.delete_product,name='delete_product'),
    path('orders/', views.manage_orders, name='manage_orders'),
    path('update-order/<int:id>/', views.update_order, name='update_order'),
    

]