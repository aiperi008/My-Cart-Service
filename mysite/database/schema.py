from pydantic import BaseModel
from typing import List


class CartCreateSchema(BaseModel):
    user: int


class CartOutputSchema(BaseModel):
    id: int
    user: int

    class Config:
        from_attributes = True


class CartItemCreateSchema(BaseModel):
    cart_id: int
    product: int
    quantity: int = 1


class CartItemUpdateSchema(BaseModel):
    product: int
    quantity: int


class CartItemOutputSchema(BaseModel):
    id: int
    cart_id: int
    product: int
    quantity: int

    class Config:
        from_attributes = True
