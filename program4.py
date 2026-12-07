class Father:
    def father_skill(self):
        print("Father: Driving")


class Mother:
    def mother_skill(self):
        print("Mother: Cooking")


class Child(Father, Mother):
    def child_skill(self):
        print("Child: Programming")


my_child = Child()

my_child.father_skill()
my_child.mother_skill()
my_child.child_skill()