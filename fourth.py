class Computer:
    def __init__(self):
        self.__maxprize=900
    def sell(self):
        print(f"The maxprize is{self.__maxprize}")
    def setmaxprize(self,prize):
        self.__maxprize = prize
object1 = Computer()
object1.sell()
object1.__maxprize = 1000
object1.sell()
object1.setmaxprize(2000)
object1.sell()