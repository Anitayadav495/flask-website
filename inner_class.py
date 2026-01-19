class Outer:
    def __init__(self):
        self.name = "Anita Yadav"
        
    class Inner:
        def __init__(self):
            self.name = "Kanika Saini"
        
        # def display(self):
        #     print("This is the inner class")
        def display(self):
            print(f"Outer class name: {self.outer.name}")
outer = Outer()
# print(outer.name)
inner = outer.Inner()
inner.display()