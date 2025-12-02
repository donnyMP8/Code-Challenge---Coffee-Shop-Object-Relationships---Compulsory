from customer import Customer
from coffee import Coffee

# Create customers and coffees
alice = Customer("Alice")
bob = Customer("Bob")

espresso = Coffee("Espresso")
latte = Coffee("Latte")

# Create orders
alice.create_order(espresso, 3.5)
alice.create_order(latte, 4.0)
bob.create_order(espresso, 5.0)

print(alice.orders())
print(alice.coffees())
print(espresso.orders())
print(espresso.customers())
print(espresso.num_orders())
print(espresso.average_price())
print(Customer.most_aficionado(espresso))
