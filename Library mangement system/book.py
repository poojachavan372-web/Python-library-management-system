class Book:
    def __init__(self, id, name, author, category):
        self.bid = id
        self.bname = name
        self.author = author
        self.category = category

    def __str__(self):
        return f'{self.bid}, {self.bname}, {self.author}, {self.category}'


if __name__ == '__main__':
    b1 = Book(101, "Python Basics", "Guido", "Programming")
    print(b1)