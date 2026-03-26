class car:
    def __init__(self,brand,model,color,price):
        self.brand=brand
        self.model=model
        self.color=color
        self.price=price
    def display_info(self):
        print("car info")
        print("brand",self.brand)
        print("model",self.model)
        print("color",self.color)
        print("price",self.price)
    def start(self):
        print(self.brand,self.model,"Starting manufacturing")

c1=car("toyota","fortuner","black",5000000)
c2=car("toyota","hylex","white",3500000)
c3=car("toyota","innova crysta","white",4000000)
c4=car("toyota","hyryder","black",5000000)
c5=car("toyota","glanza","white",1500000)
c1.display_info()
c1.start()
print("-----------")
c2.display_info()
c2.start()
print("-----------")
c3.display_info()
c3.start()
print("-----------")
c4.display_info()
c4.start()
print("-----------")
c5.display_info()
c5.start()






