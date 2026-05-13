from django.urls import path
from . import views

urlpatterns = [

    path('', views.customer_dashboard, name='customer_dashboard'),

    path('login/', views.customer_login, name='customer_login'),

    path('register/', views.customer_register, name='customer_register'),

    path('product/<str:product_code>/', views.product_details, name='product_details'),

    path('save_to_cart/<str:product_code>/', views.save_to_cart, name='save_to_cart'),

    path('cart/', views.view_cart, name='view_cart'),

    path('remove_cart/<int:id>/', views.remove_from_cart, name='remove_cart'),

    path('logout/', views.customer_logout, name='logout'),
    path('checkout/', views.checkout, name='checkout'),
    path('process_payment/', views.process_payment, name='process_payment'),
    path('orders/', views.view_orders, name='view_orders'),
    path('cancel-order/<int:id>/', views.cancel_order, name='cancel_order'),

]