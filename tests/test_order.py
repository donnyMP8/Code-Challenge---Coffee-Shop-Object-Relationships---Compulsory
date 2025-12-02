import pytest
from order import Order
from customer import Customer
from coffee import Coffee

def test_order_validation():
    c = Customer("Ben")
    coffee = Coffee("Cappuccino")

    with pytest.raises(ValueError):
        Order(c, coffee, 0.5)

    with pytest.raises(ValueError):
        Order(c, coffee, 20.0)

    with pytest.raises(TypeError):
        Order("bad", coffee, 5.0)

    with pytest.raises(TypeError):
        Order(c, "not coffee", 5.0)

def test_order_creation():
    c = Customer("Leo")
    coffee = Coffee("FlatWhite")
    order = Order(c, coffee, 4.0)

    assert order.customer == c
    assert order.coffee == coffee
    assert order.price == 4.0
