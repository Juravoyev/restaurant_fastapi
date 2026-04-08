from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy import select
from schemas import (
    CategoryCreate, CategoryOut,
    MenuItemCreate, MenuItemOut,
    OrderCreate, OrderOut, OrderList,
    OrderItemCreate, OrderItemOut, OrderItemUpdate
)
from database import Base, get_db, engine
from models import Category, MenuItem, OrderItem, Order
from typing import List
from decimal import Decimal


Base.metadata.create_all(bind=engine)

api_router = APIRouter(prefix='/api/restaurant')


@api_router.post('/categories', response_model=CategoryOut)
def create_category(category_in: CategoryCreate, db=Depends(get_db)):
    category = Category(**category_in.model_dump())
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


@api_router.get('/categories', response_model=List[CategoryOut])
def get_categories(db=Depends(get_db)):
    return db.scalars(select(Category)).all()


@api_router.post('/menuitems', response_model=MenuItemOut)
def create_menuitem(menuitem_in: MenuItemCreate, db=Depends(get_db)):
    menuitem = MenuItem(**menuitem_in.model_dump())
    db.add(menuitem)
    db.commit()
    db.refresh(menuitem)
    return menuitem


@api_router.get('/menuitems', response_model=List[MenuItemOut])
def get_menuitems(db=Depends(get_db)):
    return db.scalars(select(MenuItem)).all()


@api_router.get('/menuitems/{menuitem_id}', response_model=MenuItemOut)
def get_menuitem(menuitem_id: int, db=Depends(get_db)):
    menuitem = db.get(MenuItem, menuitem_id)

    if not menuitem:
        raise HTTPException(404, "MenuItem topilmadi")

    return menuitem



@api_router.post('/orderitems', response_model=OrderItemOut)
def create_orderitem(orderitem_in: OrderItemCreate, db=Depends(get_db)):

    menu_item = db.get(MenuItem, orderitem_in.menu_item_id)
    if not menu_item:
        raise HTTPException(404, "MenuItem topilmadi")

    order = db.get(Order, orderitem_in.order_id)
    if not order:
        raise HTTPException(404, "Order topilmadi")

    total = menu_item.price * orderitem_in.quantity

    orderitem = OrderItem(
        menu_item_id=orderitem_in.menu_item_id,
        quantity=orderitem_in.quantity,
        total=total,
        order_id=orderitem_in.order_id
    )

    db.add(orderitem)
    db.commit()
    db.refresh(orderitem)

    return orderitem

@api_router.get('/orderitems', response_model=List[OrderItemOut])
def get_orderitems(db=Depends(get_db)):
    return db.scalars(select(OrderItem)).all()


@api_router.put('/orderitems/{orderitem_id}', response_model=OrderItemOut)
def update_orderitem(orderitem_id: int, orderitem_in: OrderItemUpdate, db=Depends(get_db)):
    orderitem = db.get(OrderItem, orderitem_id)

    if not orderitem:
        raise HTTPException(404, "OrderItem topilmadi")

    orderitem.quantity = orderitem_in.quantity

    db.commit()
    db.refresh(orderitem)
    return orderitem


@api_router.delete('/orderitems/{orderitem_id}')
def delete_orderitem(orderitem_id: int, db=Depends(get_db)):
    orderitem = db.get(OrderItem, orderitem_id)

    if not orderitem:
        raise HTTPException(404, "OrderItem topilmadi")

    db.delete(orderitem)
    db.commit()

    return {"message": "Deleted"}




@api_router.post('/orders', response_model=OrderOut)
def create_order(order_in: OrderCreate, db=Depends(get_db)):

    order = Order(
        address=order_in.address,
        phone_number=order_in.phone_number,
        total=Decimal(0),   # keyin hisoblanadi
        status=False
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    return order

@api_router.get('/orders', response_model=List[OrderList])
def get_orders(db=Depends(get_db)):
    return db.scalars(select(Order)).all()


@api_router.get('/orders/{order_id}', response_model=OrderOut)
def get_order(order_id: int, db=Depends(get_db)):
    order = db.get(Order, order_id)

    if not order:
        raise HTTPException(404, "Order topilmadi")

    return order