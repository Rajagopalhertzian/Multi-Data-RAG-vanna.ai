from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, Integer, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.database.session import Base

class Customer(Base):
    __tablename__="customers"
    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(120))
    email:Mapped[str]=mapped_column(String(200),unique=True)
    city:Mapped[str]=mapped_column(String(80))
    orders:Mapped[list["Order"]]=relationship(back_populates="customer")
class Product(Base):
    __tablename__="products"
    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(160))
    category:Mapped[str]=mapped_column(String(80))
    price:Mapped[float]=mapped_column(Numeric(10,2))
    orders:Mapped[list["Order"]]=relationship(back_populates="product")
class Order(Base):
    __tablename__="orders"
    id:Mapped[int]=mapped_column(primary_key=True)
    customer_id:Mapped[int]=mapped_column(ForeignKey("customers.id"))
    product_id:Mapped[int]=mapped_column(ForeignKey("products.id"))
    quantity:Mapped[int]=mapped_column(Integer)
    order_date:Mapped[datetime]=mapped_column(DateTime,server_default=func.now())
    status:Mapped[str]=mapped_column(String(30),default="completed")
    customer:Mapped[Customer]=relationship(back_populates="orders")
    product:Mapped[Product]=relationship(back_populates="orders")
class DocumentRecord(Base):
    __tablename__="documents"
    id:Mapped[int]=mapped_column(primary_key=True)
    filename:Mapped[str]=mapped_column(String(255))
    content_hash:Mapped[str]=mapped_column(String(64),unique=True)
    created_at:Mapped[datetime]=mapped_column(DateTime,server_default=func.now())
