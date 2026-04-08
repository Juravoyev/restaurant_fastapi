from pydantic import BaseModel, Field
from typing import Optional, List
from decimal import Decimal


class CategoryBase(BaseModel):
    name: str = Field(max_length=100)


class CategoryCreate(CategoryBase):
    pass


class CategoryOut(CategoryBase):
    id: int

    class Config:
        from_attributes = True



class MenuItemBase(BaseModel):
    name: str = Field(max_length=100)
    price: Decimal
    category_id: int
    description: Optional[str] = None


class MenuItemCreate(MenuItemBase):
    pass


class MenuItemOut(MenuItemBase):
    id: int

    class Config:
        from_attributes = True



class OrderItemBase(BaseModel):
    menu_item_id: int
    quantity: int = Field(gt=0)


class OrderItemCreate(OrderItemBase):
    order_id: int


class OrderItemUpdate(BaseModel):
    order_id: int
    quantity: int = Field(gt=0)


class OrderItemOut(BaseModel):
    id: int
    menu_item_id: int
    quantity: int
    total: Decimal

    class Config:
        from_attributes = True



class OrderBase(BaseModel):
    address: str = Field(max_length=100)
    phone_number: str = Field(max_length=15)


class OrderCreate(OrderBase):
    pass


class OrderOut(BaseModel):
    id: int
    address: str
    phone_number: str
    total: Decimal
    status: bool
    order_items: List[OrderItemOut]

    class Config:
        from_attributes = True


class OrderList(BaseModel):
    id: int
    address: str
    total: Decimal
    status: bool

    class Config:
        from_attributes = True