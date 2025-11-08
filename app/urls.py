from django.urls import path
from . import views
from .views import (
    home_page, login_view, register, logout_view, product_page,
    add_to_cart, cart_page, update_cart, remove_from_cart,
    final_payment, payment_page, payment_success, order_history ,shop_view
)

urlpatterns = [
    path('home/', views.home_page, name='home_page'),
    path('', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('products/', views.product_page, name='product_page'),
    path('cart/', views.cart_page, name='cart_page'),
    path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('update_cart/<int:cart_id>/<str:action>/', views.update_cart, name='update_cart'),
    path('remove_from_cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('final_payment/', views.final_payment, name='final_payment'),
    path('payment/', views.payment_page, name='payment_page'),
    path('payment_success/', views.payment_success, name='payment_success'),
    path('history/', views.order_history, name='history'),
    path('index/', views.index_page, name='index_page'),  # New Index Page (After Login)
    path('contact/',views.contact_page, name='contact_page'),
    path('offers/',views.offer_page, name='offer_page'),
    path('products/<str:category>/', shop_view, name='product_page'), # Sorting ke liye
    path('shop/', shop_view, name='shop')
]