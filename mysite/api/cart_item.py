from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import CartItem
from mysite.database.schema import CartItemCreateSchema, CartItemUpdateSchema, CartItemOutputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

cart_item_router = APIRouter(prefix='/cart-item', tags=['CartItem'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@cart_item_router.get(path='/', response_model=List[CartItemOutputSchema])
async def cart_item_list(db: Session = Depends(get_db)):
    return db.query(CartItem).all()


@cart_item_router.get(path='/{item_id}/', response_model=CartItemOutputSchema)
async def cart_item_detail(item_id: int, db: Session = Depends(get_db)):
    item_db = db.query(CartItem).filter(CartItem.id == item_id).first()
    if not item_db:
        raise HTTPException(detail='Мындай товар жок', status_code=404)
    return item_db


@cart_item_router.post(path='/', response_model=dict)
async def cart_item_create(item: CartItemCreateSchema, db: Session = Depends(get_db)):
    new_item = CartItem(
        cart_id=item.cart_id,
        product=item.product,
        quantity=item.quantity
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return {'message': 'Товар корзинага ийгиликтүү кошулду'}


@cart_item_router.put(path='/{item_id}/', response_model=dict)
async def cart_item_update(item_id: int, item: CartItemUpdateSchema, db: Session = Depends(get_db)):
    item_db = db.query(CartItem).filter(CartItem.id == item_id).first()
    if not item_db:
        raise HTTPException(detail='Мындай товар жок', status_code=400)

    for key, value in item.dict().items():
        setattr(item_db, key, value)

    db.commit()
    db.refresh(item_db)
    return {'message': 'Товар маалыматтары озгорулду'}


@cart_item_router.delete(path='/{item_id}/', response_model=dict)
async def cart_item_delete(item_id: int, db: Session = Depends(get_db)):
    item_db = db.query(CartItem).filter(CartItem.id == item_id).first()
    if not item_db:
        raise HTTPException(detail='Мындай товар жок', status_code=400)

    db.delete(item_db)
    db.commit()
    return {'message': 'Товар корзинадан очурулду'}
