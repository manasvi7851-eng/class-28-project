class Base:
    def __init__(self):
        self.a = "hello"
        self._b = "hello"
class Derived(Base):
    def __init__(self):
        Base.__init__(self)
        print("Calling private method in Base class")
        print(self._b)
object1 = Derived()
print(object1.a)