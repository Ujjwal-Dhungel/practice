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