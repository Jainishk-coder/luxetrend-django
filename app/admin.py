from django.contrib import admin
from .models import Category, SubCategory, Product, CartItem, Cart, Payment, Order

admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(Product)
admin.site.register(CartItem)
admin.site.register(Cart)
admin.site.register(Payment)
admin.site.register(Order)