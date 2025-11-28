class Person:
    def __init__(self, name, age, gender, city, occupation):
        self.name = name
        self.age = age
        self.gender = gender
        self.city = city
        self.occupation = occupation

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)
        print("City:", self.city)
        print("Occupation:", self.occupation)
        print("-" * 30)


p1 = Person("Aryaveer", 18, "Male", "Gurugram", "Student")
p2 = Person("Kabir", 18, "Male", "Delhi", "Student")
p3 = Person("Madhav", 22, "Male", "Chennai", "Engineer")
p4 = Person("Sruti", 23, "Female", "Tripura", "Doctor")
p5 = Person("Aryan", 24, "Male", "Pune", "Developer")

print("Details of Persons:")
p1.display()
p2.display()
p3.display()
p4.display()
p5.display()
