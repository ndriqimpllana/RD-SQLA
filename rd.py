from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import sessionmaker, relationship, declarative_base, Session
from typing import List, Optional

# Constants
DATABASE_URL = 'sqlite:///shop.db'

# SQLAlchemy Base
Base = declarative_base()

class User(Base):
    """Represents a user in the system."""
    __tablename__ = 'User'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    orders = relationship("Order", back_populates="user", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<User(id={self.id}, name='{self.name}', email='{self.email}')>"


class Product(Base):
    """Represents a product available for purchase."""
    __tablename__ = 'Product'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False)
    orders = relationship("Order", back_populates="product")

    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', price={self.price})>"


class Order(Base):
    """Represents an order placed by a user for a product."""
    __tablename__ = 'Order'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('User.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('Product.id'), nullable=False)
    quantity = Column(Integer, default=1)
    
    user = relationship("User", back_populates="orders")
    product = relationship("Product", back_populates="orders")

    def __repr__(self):
        return f"<Order(id={self.id}, user_id={self.user_id}, product_id={self.product_id}, quantity={self.quantity})>"


def init_db(engine):
    """Initializes the database by dropping and creating all tables."""
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)


def create_sample_data(session: Session):
    """Populates the database with sample users, products, and orders."""
    # Adding Users
    user_1 = User(name="Ndricim Pllana", email="ndriqim@example.com")
    user_2 = User(name="Donat Pllana", email="donat@example.com")
    session.add_all([user_1, user_2])
    session.flush() # Flush to get IDs

    # Adding Products
    product_1 = Product(name="Laptop", price=1200)
    product_2 = Product(name="Smartphone", price=800)
    product_3 = Product(name="Headphones", price=150)
    session.add_all([product_1, product_2, product_3])
    session.flush()

    # Adding Orders
    orders = [
        Order(user_id=user_1.id, product_id=product_1.id, quantity=1),
        Order(user_id=user_1.id, product_id=product_3.id, quantity=2),
        Order(user_id=user_2.id, product_id=product_2.id, quantity=3),
        Order(user_id=user_2.id, product_id=product_3.id, quantity=4)
    ]
    session.add_all(orders)
    session.commit()
    print("Sample data created successfully.")


def get_users(session: Session):
    """Retrieves and prints all users."""
    print("\n--- Users ---")
    users = session.query(User).all()
    for user in users:
        print(f"ID: {user.id}, Name: {user.name}, Email: {user.email}")


def get_products(session: Session):
    """Retrieves and prints all products."""
    print("\n--- Products ---")
    products = session.query(Product).all()
    for product in products:
        print(f"Product: {product.name}, Price: {product.price}")


def get_orders(session: Session):
    """Retrieves and prints all orders."""
    print("\n--- Orders ---")
    orders = session.query(Order).all()
    for order in orders:
        print(f"User: {order.user.name}, Product: {order.product.name}, Quantity: {order.quantity}")


def update_product_price(session: Session, product_name: str, new_price: int):
    """Updates the price of a specific product."""
    product = session.query(Product).filter_by(name=product_name).first()
    if product:
        print(f"\nUpdating price of {product_name} to {new_price}...")
        product.price = new_price
        session.commit()
    else:
        print(f"\nProduct {product_name} not found.")


def delete_user(session: Session, user_id: int):
    """Deletes a user by ID."""
    user = session.query(User).filter(User.id == user_id).first()
    if user:
        print(f"\nDeleting user with ID {user_id}...")
        session.delete(user)
        session.commit()
    else:
        print(f"\nUser with ID {user_id} not found.")


def main():
    """Main execution function."""
    engine = create_engine(DATABASE_URL)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()

    try:
        init_db(engine)
        create_sample_data(session)

        get_users(session)
        get_products(session)
        get_orders(session)

        update_product_price(session, "Laptop", 1300)
        
        # We need to fetch users again to get the ID for deletion safely, 
        # or just use a known ID from the sample data logic if valid.
        # For this script, we know user_2 was created second.
        # Let's find Donat Pllana dynamically to be safe.
        user_to_delete = session.query(User).filter_by(name="Donat Pllana").first()
        if user_to_delete:
            delete_user(session, user_to_delete.id)

        # Verify deletion
        get_users(session)

    except Exception as e:
        print(f"An error occurred: {e}")
        session.rollback()
    finally:
        session.close()


if __name__ == "__main__":
    main()
