from django.contrib import admin
from shop.models.products import Products
from shop.models.category import Category
from shop.models.customer import Customer
from shop.models.orders import Order

admin.site.register(Products)
admin.site.register(Category)
admin.site.register(Customer)
admin.site.register(Order)
