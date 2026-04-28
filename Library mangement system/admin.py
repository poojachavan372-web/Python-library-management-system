from bookmanage import BookManage

class Admin:

    def __init__(self):
        bm = BookManage()
        ch = 0

        while ch != '7':

            print("""
1. Add Book
2. Update Book
3. Delete Book
4. Search Book
5. Show All Books
6. Change Password
7. Exit
""")

            ch = input("Enter choice:")

            if ch == '1':
                bm.addBook()

            elif ch == '2':
                bm.updBook()

            elif ch == '3':
                bm.delBook()

            elif ch == '4':
                bm.searchBook()

            elif ch == '5':
                bm.showAllBooks()

            elif ch == '6':
                Admin.changePassword()

            elif ch == '7':
                print("Logged out...")

            else:
                print("Invalid choice")

    def changePassword():
        print("Password changed")


if __name__ == "__main__":
    a = Admin()