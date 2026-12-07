import csv 

class Item:
    pay_rate = 0.8 #the pay rate after 20% discount 
    all = []
    def __init__(self , name: str  , price: float , quantity=0):
        #Run Validation to th received arguments
        assert price >= 0 ,f"Price {price} is not greater than zero!"
        assert quantity >= 0 ,f"Quantity {quantity} is not greater or equal to zero!"


        #Assign to self object 
        self.name = name
        self.price = price 
        self.quantity = quantity

        #Action to execute 
        Item.all.append(self)


    def calculate_total_price(self ):
        return self.price * self.quantity;
    
    def apply_discount(self):
        self.price = self.price * self.pay_rate

    @classmethod # allow to become class methos and allow to read data from csv 
    def instantiate_from_csv(cls):
        with open('item.csv' , 'r') as f:
            reader = csv.DictReader(f)
            items = list(reader)
        for item in items:
            print(item)
              
    def __repr__(self):
        return f"Item('{self.name} , {self.price} , {self.quantity}')"
        #representin your object 

# item1 = Item("Phone" , 100 , 1 ); #creation  object 
# item1.apply_discount()

# print(item1.price)

# item2 =  Item("Laptop", 1000 , 3)

# item2.pay_rate = 0.7 
# item2.apply_discount()

# print(item2.price)

# print(item1.calculate_total_price())
# print(item2.calculate_total_price())

# print(Item.__dict__) # All the attributes for class level

# print(item1.__dict__)# All the attributes for instance level 

# print(item2.pay_rate)

# item1 = Item("Phone" , 100 , 1)
# item2 = Item("Laptop" , 1000 , 3) 
# item3 = Item("Cable" , 10 , 5 )
# item4 = Item("Mouse" , 50 , 5 )
# item5 = Item("Keyboard" , 75 , 5 ) 

# print(Item.all)
# the out put offive insttance 
# [<__main__.Item object at 0x73a84807f260>, <__main__.Item object at 0x73a84807f290>, <__main__.Item object at 0x73a84807f2c0>, <__main__.Item object at 0x73a84807f380>, <__main__.Item object at 0x73a84807f3b0>]

# for instance in Item.all :
#     print(instance.name)

#      # Phone
#      # Laptop
#      # Cable
#      # Mouse
#      # Keyboard

#CSV = Comman separeted value 

Item.instantiate_from_csv()