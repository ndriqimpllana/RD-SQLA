import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from rd import Base, User, Product, Order, update_product_price, delete_user

@pytest.fixture
def session():
    """Creates a new database session for a test."""
    engine = create_engine('sqlite:///:memory:')
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()

def test_create_user(session):
    user = User(name="Test User", email="test@example.com")
    session.add(user)
    session.commit()

    retrieved_user = session.query(User).filter_by(name="Test User").first()
    assert retrieved_user is not None
    assert retrieved_user.email == "test@example.com"

def test_create_product(session):
    product = Product(name="Test Product", price=100)
    session.add(product)
    session.commit()

    retrieved_product = session.query(Product).filter_by(name="Test Product").first()
    assert retrieved_product is not None
    assert retrieved_product.price == 100

def test_create_order(session):
    user = User(name="Buyer", email="buyer@example.com")
    product = Product(name="Item", price=50)
    session.add_all([user, product])
    session.commit()

    order = Order(user_id=user.id, product_id=product.id, quantity=2)
    session.add(order)
    session.commit()

    retrieved_order = session.query(Order).first()
    assert retrieved_order is not None
    assert retrieved_order.user.name == "Buyer"
    assert retrieved_order.product.name == "Item"
    assert retrieved_order.quantity == 2

def test_update_product_price(session):
    product = Product(name="Old Price Item", price=100)
    session.add(product)
    session.commit()

    update_product_price(session, "Old Price Item", 150)
    
    updated_product = session.query(Product).filter_by(name="Old Price Item").first()
    assert updated_product.price == 150

def test_delete_user(session):
    user = User(name="To Delete", email="delete@example.com")
    session.add(user)
    session.commit()

    delete_user(session, user.id)

    deleted_user = session.query(User).filter_by(name="To Delete").first()
    assert deleted_user is None
