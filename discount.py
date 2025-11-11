class Discount:

    def __init__(self, price):
        self.price = price

    def apply_discount(self):
        return self.price

class VIPDiscount(Discount):
    def apply_discount(self):
        return self.price * 0.8 # 20% discount

class NewCoustomerDiscount(Discount):
    def apply_discount(self):
        return self.price * 0.9

if __name__ == '__main__':
    price = 1000
    mydiscount3 = Discount(price)
    newprice_3 = mydiscount3.apply_discount()
    print(f"Old Price:{price} , for regular :New price {newprice_3}")

    price = 1000
    mydiscount1 = VIPDiscount(price)
    newprice_1 = mydiscount1.apply_discount()
    print(f"Old Price:{price} ,for VIP: New price {newprice_1}")

    price = 1000
    mydiscount2 = NewCoustomerDiscount(price)
    newprice_2 = mydiscount2.apply_discount()
    print(f"Old Price:{price} ,for NewCustomer: New price {newprice_2}")

