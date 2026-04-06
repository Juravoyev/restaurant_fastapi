from database import Base
from datetime import datetime
from decimal import Decimal
from typing import Optional, List
from sqlalchemy import String, Integer, Boolean, Text, func, ForeignKey, Numeric, CHAR
from sqlalchemy.orm import Mapped, mapped_column, relationship


class Category(Base):
    __tablename__='categories'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(length=100), nullable=False)
    
    menu_items: Mapped[List["MenuItem"]] = relationship(back_populates='category', cascade="all, delete-orphan")


class MenuItem(Base):
    __tablename__='menu_items'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    price: Mapped[Decimal] = mapped_column(Numeric(12,2))
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id", ondelete='CASCADE'))
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    category: Mapped["Category"] = relationship(back_populates="menu_items")
    order_items: Mapped[List["OrderItem"]]= relationship(back_populates="menu_item", cascade="all, delete-orphan")


class Order(Base):
    __tablename__='orders'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    address: Mapped[str] = mapped_column(String(100),nullable=False)
    total: Mapped[Decimal] = mapped_column(Numeric(12,2), nullable=False)
    phone_number: Mapped[str] = mapped_column(CHAR(12), nullable=False)
    status: Mapped[bool] = mapped_column(Boolean, default=False)

    order_items: Mapped[List["OrderItem"]] = relationship(back_populates="order", cascade="all, delete-orphan")

class OrderItem(Base):
    __tablename__='order_items'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    menu_item_id: Mapped[int] = mapped_column(ForeignKey("menu_items.id", ondelete='CASCADE'))
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    total: Mapped[Decimal] = mapped_column(Numeric(12,2), nullable=False)
    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id", ondelete='CASCADE'))


    menu_item: Mapped["MenuItem"] = relationship(back_populates="order_items")
    order: Mapped["Order"] = relationship(back_populates="order_items")


    