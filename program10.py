class Animal:
    def __init__(self, name):
        self.name = name

    def show(self):
        print("Animal Name:", self.name)


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def display(self):
        super().show()
        print("Dog Breed:", self.breed)


dog = Dog("Tommy", "Labrador")

dog.display()