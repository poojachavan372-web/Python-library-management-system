from book import Book

class BookManage:

    def addBook(self):
        try:
            id = input("Enter Book ID:")
            name = input("Enter Book Name:")
            author = input("Enter Author Name:")
            category = input("Enter Category:")

            b1 = Book(id, name, author, category)

            with open("books.txt", "a") as fp:
                fp.write(str(b1) + "\n")

            print("Book added successfully")

        except Exception as e:
            print("Error:", e)

    def showAllBooks(self):
        try:
            with open("books.txt", "r") as fp:
                for line in fp:
                    print(line.strip())

        except FileNotFoundError:
            print("No books found")

    def searchBook(self):
        try:
            id = input("Enter Book ID to search:")
            found = False

            with open("books.txt", "r") as fp:
                for line in fp:
                    data = line.split(", ")
                    if id == data[0]:
                        print("Book Found:", line)
                        found = True

            if not found:
                print("Book not found")

        except Exception as e:
            print("Error:", e)

    def delBook(self):
        try:
            id = input("Enter Book ID to delete:")
            allData = []
            found = False

            with open("books.txt", "r") as fp:
                for line in fp:
                    data = line.split(", ")
                    if id == data[0]:
                        found = True
                    else:
                        allData.append(line)

            if found:
                with open("books.txt", "w") as fp:
                    for line in allData:
                        fp.write(line)

                print("Book deleted successfully")
            else:
                print("Book not found")

        except Exception as e:
            print("Error:", e)

    def updBook(self):
        try:
            id = input("Enter Book ID:")
            allData = []
            found = False

            with open("books.txt", "r") as fp:
                for line in fp:
                    data = line.split(", ")

                    if id == data[0]:
                        found = True

                        chk = input("Change name (y/n):")
                        if chk.lower() == 'y':
                            data[1] = input("Enter new name:")

                        chk = input("Change author (y/n):")
                        if chk.lower() == 'y':
                            data[2] = input("Enter new author:")

                        chk = input("Change category (y/n):")
                        if chk.lower() == 'y':
                            data[3] = input("Enter new category:") + "\n"

                        line = f"{data[0]}, {data[1]}, {data[2]}, {data[3]}"

                    allData.append(line)

            if found:
                with open("books.txt", "w") as fp:
                    for line in allData:
                        fp.write(line)

                print("Book updated successfully")
            else:
                print("Book not found")

        except Exception as e:
            print("Error:", e)