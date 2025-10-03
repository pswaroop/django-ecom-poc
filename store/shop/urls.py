from django.urls import path
from .views.home import Index, AddToCartAjax
from .views.cart import Cart
from .views.orders import OrderView
from .views.login import Login, logout
from .views.signup import Signup
from .views.checkout import CheckOut

urlpatterns = [
    # path('store/', Index.as_view(), name='store'),
    path('', Index.as_view(), name='home'),
    path('cart/', Cart.as_view(), name='cart'),
    path('orders/', OrderView.as_view(), name='orders'),
    path('login/', Login.as_view(), name='login'),
    path('signup/', Signup.as_view(), name='signup'),
    path('checkout/', CheckOut.as_view(), name='checkout'),
    path('logout/', logout, name='logout'),
    path('add-to-cart/', AddToCartAjax.as_view(), name='add_to_cart_ajax'),
]
