class computer:
    #class valiable and institance variable
    #class variable 
    # cpu = "i5"
    brand = "Telusko AI"
    

    def __init__(self , cpu , ram , ssd):
        #institace variabel variable belong to objec 
        print("init called")
        self.cpu = cpu
        self.ram = ram
        self.ssd = ssd

        

    def config(self):  #this have self is instance method
        print("config :" , self.cpu , self.ram , self.ssd)

    @classmethod # this the decorator to allow to make it class function  
    def info(cls):
        return cls.brand
    
    @staticmethod  #static method 
    def gb_to_bytes(gb):
        return gb * (1024 ** 3)

    


com1 = computer("i5" , "16GB" , "512GB")
com2 = computer("I9" , "96GB" , "2TB")
# com1.cpu = "15"

# computer.config(com1)
# computer.config(com2)

print (com2.cpu)

com1.config()
com2.config()

# print(computer.info())

print(computer.gb_to_bytes(16))