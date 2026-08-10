from mysite.database.models import Cart, CartItem
from sqladmin import ModelView


class CartAdmin(ModelView, model=Cart):
    column_list = [Cart.id, Cart.user]


class CartItemAdmin(ModelView, model=CartItem):
    column_list = [CartItem.id, CartItem.cart_id, CartItem.product, CartItem.quantity]
