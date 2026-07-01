#Write a program to create a class with following variables and methods -
#Private variable named privateVar that contains an integer value.
#Create a private function privMeth that prints a message.
#Create a function hello that prints the value of privateVar.
#Create an object for the class and call all functions.
class X:
    __privateVar=89
    def __privMeth(self):
        print("I am inside X class")
    def hello (self):
        print(f"Private value is {X.__privateVar}")
object1 = X()
object1.hello()
object1.__privMeth()