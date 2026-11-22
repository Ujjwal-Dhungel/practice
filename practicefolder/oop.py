class Practice:
    def __init__(self,name,age,sub):
        self.name=name
        self.age=age
        self.sub=sub
    def display(self):
        print(f"Name is {self.name}")
        print(f"Age is {self.age}")
        print(f"Subject is {self.sub}")
p=Practice("ujjwal",20,"Math")
p.display()

class Practice:
    def setdetails(self,name,age,sub):
        self.name=name
        self.age=age
        self.sub=sub
    def displaydetails(self):
        print(f"NAme is :{self.name}")
        print(f"Age is :{self.age}")
        print(f"Subject is :{self.sub}")

p =Practice()
p.setdetails("Ram",20,"AI")
p.displaydetails()