from django.shortcuts import render, redirect

from django.contrib.auth.hashers import check_password
from shop.models.customer import Customer
from django.views import View

from shop.models.products import Products
from shop.models.orders import Order


class CheckOut(View):
    def get(self, request):
        return render(request, 'checkout.html')

    def post(self, request):
        address = request.POST.get('address')
        phone = request.POST.get('phone')
        customer = request.session.get('customer')
        if not customer:
            return redirect('login')
        try:
            customer_obj = Customer.objects.get(id=customer)
        except Customer.DoesNotExist:
            return redirect('login')
        cart = request.session.get('cart')
        if not cart:
            return redirect('cart')
        products = Products.get_products_by_id(list(cart.keys()))
        for product in products:
            order = Order(customer=customer_obj,
                          product=product,
                          price=product.price,
                          address=address,
                          phone=phone,
                          quantity=cart.get(str(product.id)))
            order.save()
        request.session['cart'] = {}
        return redirect('orders')