from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship


engine = create_engine('sqlite:///shop.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class User(Base):
    __tablename__ = 'User'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    orders = relationship("Order", back_populates="user")


class Product(Base):
    __tablename__ = 'Product'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Integer)
    orders = relationship("Order", back_populates="product")


class Order(Base):
    __tablename__ = 'Order'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('User.id'))
    product_id = Column(Integer, ForeignKey('Product.id'))
    quantity = Column(Integer)
    user = relationship("User", back_populates="orders")
    product = relationship("Product", back_populates="orders")

Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

# Adding Users
user_1 = User(name="Ndricim Pllana", email="ndriqim@example.com")
user_2 = User(name="Donat Pllana", email="donat@example.com")
session.add(user_1)
session.add(user_2)

# Adding Products
product_1 = Product(name="Laptop", price=1200)
product_2 = Product(name="Smartphone", price=800)
product_3 = Product(name="Headphones", price=150)
session.add(product_1)
session.add(product_2)
session.add(product_3)

session.commit()

# Adding Orders
order_1 = Order(user_id=user_1.id, product_id=product_1.id, quantity=1)
order_2 = Order(user_id=user_1.id, product_id=product_3.id, quantity=2)
order_3 = Order(user_id=user_2.id, product_id=product_2.id, quantity=3)
order_4 = Order(user_id=user_2.id, product_id=product_3.id, quantity=4)
session.add(order_1)
session.add(order_2)
session.add(order_3)
session.add(order_4)

session.commit()

# Retrieve all users and print their information
print("--- Users ---")
users = session.query(User).all()
for user in users:
    print(f"ID: {user.id}, Name: {user.name}, Email: {user.email}")

# Retrieve all products and print their name and price
print("\n--- Products ---")
products = session.query(Product).all()
for product in products:
    print(f"Product: {product.name}, Price: {product.price}")

# Retrieve all orders, showing the user’s name, product name, and quantity
print("\n--- Orders ---")
orders = session.query(Order).all()
for order in orders:
    print(f"User: {order.user.name}, Product: {order.product.name}, Quantity: {order.quantity}")

# Update a product’s price
product_to_update = session.query(Product).filter_by(name="Laptop").first()
if product_to_update:
    product_to_update.price = 1300
    session.commit()

# Delete a user by ID
user_to_delete_id = user_2.id
session.query(User).filter(User.id == user_to_delete_id).delete()
session.commit()
