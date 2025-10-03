from django.contrib import admin
from django.urls import path
from .home import Index, store
from .signup import Signup
from .login import Login, logout
from .cart import Cart
from .checkout import CheckOut
from .orders import OrderView
from shop.middlewares.auth import AuthMiddleware as auth_middleware


urlpatterns = [
    path('', Index.as_view(), name='home'),
    path('store', store, name='store'),

    path('signup', Signup.as_view(), name='signup'),
    path('login', Login.as_view(), name='login'),
    path('logout', logout, name='logout'),
    path('cart', auth_middleware(Cart.as_view()), name='cart'),
    path('check-out', CheckOut.as_view(), name='checkout'),
    path('orders', auth_middleware(OrderView.as_view()), name='orders'),

]