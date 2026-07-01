class Book:
    def __init__(self,name,writer,pages):
        self.name=name
        self.writer = writer
        self.pages = pages
    def __len__(self):
        return int(self.pages)
object1 = Book("Shopkeeper","Ava Martins","79")
print(len(object1))