from fastapi import FastAPI
from mysite.api import cart, cart_item
import uvicorn
from mysite.admin.setup import setup_admin

cart_app = FastAPI(title='Cart service')
cart_app.include_router(cart.cart_router)
cart_app.include_router(cart_item.cart_item_router)
setup_admin(cart_app)

if __name__ == '__main__':
    uvicorn.run(cart_app, host='127.0.0.1', port=8002)
