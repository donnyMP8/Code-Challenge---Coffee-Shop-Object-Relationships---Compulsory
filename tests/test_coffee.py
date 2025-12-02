import pytest
from coffee import Coffee
from customer import Customer

def test_coffee_name_validation():
    with pytest.raises(ValueError):
        Coffee("A")
    with pytest.raises(TypeError):
        Coffee(123)

def test_coffee_orders_and_customers():
    c = Customer("Mark")
    coffee = Coffee("Latte")
    c.create_order(coffee, 4.5)

    assert len(coffee.orders()) == 1
    assert coffee.customers() == [c]

def test_num_orders_and_average_price():
    c = Customer("Mary")
    coffee = Coffee("Americano")

    c.create_order(coffee, 3.0)
    c.create_order(coffee, 5.0)

    assert coffee.num_orders() == 2
    assert coffee.average_price() == 4.0
