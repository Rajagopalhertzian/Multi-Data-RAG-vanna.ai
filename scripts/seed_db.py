from datetime import datetime,timedelta
from decimal import Decimal
from backend.database.session import Base,engine,SessionLocal
from backend.database.models import Customer,Product,Order
Base.metadata.create_all(bind=engine)
db=SessionLocal()
try:
    if db.query(Customer).count()==0:
        cs=[Customer(name=n,email=f"{n.lower().replace(' ','')}@example.com",city=c)
            for n,c in [("Asha Rao","Bengaluru"),("Kabir Shah","Mumbai"),("Mira Iyer","Chennai"),("Dev Mehta","Pune")]]
        ps=[Product(name=n,category=c,price=Decimal(p)) for n,c,p in [
            ("Wireless Mouse","Accessories","799"),("Mechanical Keyboard","Accessories","3499"),
            ("USB-C Hub","Electronics","2199"),("Laptop Stand","Office","1499")]]
        db.add_all(cs+ps);db.flush()
        for i in range(24):
            db.add(Order(customer_id=cs[i%4].id,product_id=ps[i%4].id,quantity=i%4+1,
                status="refunded" if i%6==0 else "completed",
                order_date=datetime.now()-timedelta(days=i*3)))
        db.commit()
    print("Sample database ready.")
finally:db.close()
