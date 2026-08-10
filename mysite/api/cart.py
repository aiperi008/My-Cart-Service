from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Cart
from mysite.database.schema import CartCreateSchema, CartOutputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

cart_router = APIRouter(prefix='/cart', tags=['Cart'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@cart_router.get(path='/', response_model=List[CartOutputSchema])
async def cart_list(db: Session = Depends(get_db)):
    return db.query(Cart).all()


@cart_router.get(path='/{cart_id}/', response_model=CartOutputSchema)
async def cart_detail(cart_id: int, db: Session = Depends(get_db)):
    cart_db = db.query(Cart).filter(Cart.id == cart_id).first()
    if not cart_db:
        raise HTTPException(detail='Мындай корзина жок', status_code=404)
    return cart_db


@cart_router.post(path='/', response_model=dict)
async def cart_create(cart: CartCreateSchema, db: Session = Depends(get_db)):
    cart_db = db.query(Cart).filter(Cart.user == cart.user).first()
    if cart_db:
        raise HTTPException(detail='Бул пайдалануучунун корзинасы бар экен', status_code=400)

    new_cart = Cart(user=cart.user)
    db.add(new_cart)
    db.commit()
    db.refresh(new_cart)
    return {'message': 'Корзина ийгиликтүү түзүлдү'}


@cart_router.put(path='/{cart_id}/', response_model=dict)
async def cart_update(cart_id: int, cart: CartCreateSchema, db: Session = Depends(get_db)):
    cart_db = db.query(Cart).filter(Cart.id == cart_id).first()
    if not cart_db:
        raise HTTPException(detail='Мындай корзина жок', status_code=400)

    for key, value in cart.dict().items():
        setattr(cart_db, key, value)

    db.commit()
    db.refresh(cart_db)
    return {'message': 'Корзина маалыматтары озгорулду'}


@cart_router.delete(path='/{cart_id}/', response_model=dict)
async def cart_delete(cart_id: int, db: Session = Depends(get_db)):
    cart_db = db.query(Cart).filter(Cart.id == cart_id).first()
    if not cart_db:
        raise HTTPException(detail='Мындай корзина жок', status_code=400)

    db.delete(cart_db)
    db.commit()
    return {'message': 'Корзина очурулду'}
