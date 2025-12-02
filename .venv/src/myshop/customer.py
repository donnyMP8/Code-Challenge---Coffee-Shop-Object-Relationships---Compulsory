from order import Order

class Customer:
    all_customers = []

    def __init__(self, name: str):
        self.name = name
        Customer.all_customers.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Customer name must be a string")
        if not (1 <= len(value) <= 15):
            raise ValueError("Customer name must be 1-15 characters")
        self._name = value

    def orders(self):
        return [order for order in Order.all_orders if order.customer == self]

    def coffees(self):
        return list({order.coffee for order in self.orders()})

    def create_order(self, coffee, price):
        return Order(self, coffee, price)

    @classmethod
    def most_aficionado(cls, coffee):
        totals = {}
        for order in Order.all_orders:
            if order.coffee == coffee:
                totals[order.customer] = totals.get(order.customer, 0) + order.price

        if not totals:
            return None

        return max(totals, key=totals.get)
