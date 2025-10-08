class myself:
    def __init__(self,name, age , hobby):
        self.name = name
        self.age = age
        self.hobby = hobby

    def sapa(self):
        print(f"{self.name} says: Good")

    def info(self):
        print(f"i am {self.age} years old.") 
    
    def main(self):
        print(f"{self.hobby}")

inform = myself("Rhandy" , "16", "playing futsal")  

print(inform.name)
print(inform.age)
print(inform.hobby)

inform.sapa()
inform.info()
inform.main()