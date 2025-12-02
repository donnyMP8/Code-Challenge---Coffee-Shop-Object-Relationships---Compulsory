
import pytest
from customer import Customer
from coffee import Coffee
from order import Order

def test_customer_name_validation():
    with pytest.raises(ValueError):
        Customer("")
    with pytest.raises(ValueError):
        Customer("ThisNameIsWayTooLong")
    with pytest.raises(TypeError):
        Customer(123)

def test_customer_orders_and_coffees():
    c = Customer("Bob")
    coffee = Coffee("Latte")
    c.create_order(coffee, 5.0)

    assert len(c.orders()) == 1
    assert c.coffees() == [coffee]

def test_create_order():
    c = Customer("Alice")
    coffee = Coffee("Mocha")
    order = c.create_order(coffee, 4.5)

    assert isinstance(order, Order)
    assert order.customer == c
    assert order.coffee == coffee

def test_most_aficionado():
    c1 = Customer("Tom")
    c2 = Customer("Jerry")
    coffee = Coffee("Espresso")

    c1.create_order(coffee, 4.0)
    c1.create_order(coffee, 3.0)
    c2.create_order(coffee, 5.0)

    assert Customer.most_aficionado(coffee) == c1
