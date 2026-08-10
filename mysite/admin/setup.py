from .views import CartAdmin, CartItemAdmin
from fastapi import FastAPI
from sqladmin import Admin
from mysite.database.db import engine


def setup_admin(cart_app: FastAPI):
    admin = Admin(cart_app, engine)
    admin.add_view(CartAdmin)
    admin.add_view(CartItemAdmin)
