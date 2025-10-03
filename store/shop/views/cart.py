from django.shortcuts import render, redirect
from django.views import View
from shop.models.products import Products

class Cart(View):
    def get(self, request):
        cart = request.session.get('cart')
        product_ids = list(cart.keys()) if cart else []
        products = Products.get_products_by_id(product_ids)
        return render(request, 'cart.html', {'products': products})
    