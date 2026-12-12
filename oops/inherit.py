# inheritance --> one class(child class) is derived from another class(Parent class)

class __Parent:
    def func1(self):
        print("This function is in parent class.")

class Child(__Parent):
    def func2(self):
        print("This function is in child class.")

# Example usage
child = Child()
child.func1()  # Output: This function is in parent class.
child.func2()  # Output: This function is in child class.