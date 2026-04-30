from django.urls import path
from .views import (
    index,
    product_detail,
    cart_view,
    add_to_cart,
    remove_from_cart,
    register_view,
    login_view,
    logout_view,
    contact_view,
    checkout_pay,  
)

urlpatterns = [
    path('', index, name='index'),
    path('product/<int:pk>/', product_detail, name='product_detail'),

    path('cart/', cart_view, name='cart'),
    path('cart/add/<int:pk>/', add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:item_id>/', remove_from_cart, name='remove_from_cart'),
    path('contact.html', contact_view, name='contact'),

    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    
    path('checkout/pay/', checkout_pay, name='checkout_pay'), 
]