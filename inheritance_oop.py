class Parents:
    
    #Data/Properties of the class
    def __init__(self, name: str, address: str): 
        
        self.name = name
        self.address = address

    #Function
    def owning_motobike(self):
        print("Owning a Motobike")

    def owning_car(self):
        print("Owning a Car")   


#Import from different file: from paresnt_ecnapsulation we import Parents

class Child(Parents):

    #Data / Properties of the class
    def __init__(self, name: str, gender: str):
        super().__init__("John Doe", "123 Main St") # Call the parent class constructor to initialize inherited properties

        self.name = name
        self.gender = gender

    #Function
    def being_a_good_student(self):
        pass

minea = Child("Minea", "Female")
print(f"Child: {minea.name}, Gender: {minea.gender} ") # Output
print("=================================")
print(minea.name) # Output: Minea
print(minea.address) # Output: 123 Main St
minea.owning_motobike() # Output: Owning a Motobike

makara = Child("Makara", "Male")
print(f"Child: {makara.name}, Gender: {makara.gender} ") # Output
print("=================================")
print(makara.name) # Output: Makara
print(makara.address) # Output: 123 Main St
makara.owning_motobike() # Output: Owning a Motobike
