
Library Inventory System
ASSIGNMENT THREE
#-------------------------------------------------------------
# TASK 1: PROJECT SETUP + WELCOME MESSAGE
# ------------------------------------------------------------

print("\n---------- Welcome to the Library Inventory System -----------\n")



#------------------------------------------------------------
# TASK 2: BOOK CLASS & MEMBER CLASS
#-------------------------------------------------------------

# ------------------------- Book Class ---------------------------
class Book:
    def __init__(self, title, author, isbn, available=True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = available

    def borrow(self):
        """Marks the book as not available."""
        if self.available:
            self.available = False
            return True
        return False

    def return_book(self):
        """Marks the book as available."""
        self.available = True


# ------------------------- Member Class -------------------------
class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def borrow_book(self, book):
        """Adds book ISBN to member borrowing list."""
        if book.borrow():
            self.borrowed_books.append(book.isbn)
            return True
        return False

    def return_book(self, book):
        """Removes book ISBN from borrowing list."""
        if book.isbn in self.borrowed_books:
            self.borrowed_books.remove(book.isbn)
            book.return_book()
            return True
        return False

    def list_books(self):
        return self.borrowed_books



# -------------------------------------------------------------
# TASK 3: LIBRARY MANAGEMENT LOGIC
# TASK 4: FILE PERSISTENCE USING JSON
# TASK 5: ANALYTICS FEATURE
# -------------------------------------------------------------

import json

class Library:
    books_file = "books.json"
    members_file = "members.json"

    def __init__(self):
        self.books = []
        self.members = []
        self.load_data()   # (Task 4)

    # ---------------------- Add Book ----------------------
    def add_book(self, book):
        self.books.append(book)
        self.save_data()

    # -------------------- Register Member ------------------
    def register_member(self, member):
        self.members.append(member)
        self.save_data()

    # ---------------------- Find Book ----------------------
    def find_book(self, isbn):
        for b in self.books:
            if b.isbn == isbn:
                return b
        return None

    # --------------------- Find Member ---------------------
    def find_member(self, member_id):
        for m in self.members:
            if m.member_id == member_id:
                return m
        return None

    # ----------------------- Lend Book -----------------------
    def lend_book(self, member_id, isbn):
        member = self.find_member(member_id)
        book = self.find_book(isbn)

        if member and book and book.available:
            member.borrow_book(book)
            self.save_data()
            return True
        return False

    # ---------------------- Take Return ----------------------
    def take_return(self, member_id, isbn):
        member = self.find_member(member_id)
        book = self.find_book(isbn)

        if member and book:
            member.return_book(book)
            self.save_data()
            return True
        return False

    # -------------- TASK 4: FILE SAVE ------------------------
    def save_data(self):
        try:
            with open(self.books_file, "w") as f:
                json.dump([b.__dict__ for b in self.books], f, indent=4)

            with open(self.members_file, "w") as f:
                json.dump([m.__dict__ for m in self.members], f, indent=4)

        except:
            print("Error saving data.")

    # -------------------- TASK 4: FILE LOAD -----------------
    def load_data(self):
        try:
            with open(self.books_file, "r") as f:
                data = json.load(f)
                self.books = [
                    Book(d["title"], d["author"], d["isbn"], d["available"])
                    for d in data
                ]
        except:
            self.books = []

        try:
            with open(self.members_file, "r") as f:
                data = json.load(f)
                members = []
                for d in data:
                    m = Member(d["name"], d["member_id"])
                    m.borrowed_books = d["borrowed_books"]
                    members.append(m)
                self.members = members
        except:
            self.members = []

    # ------------------------ TASK 5: ANALYTICS ------------------------
    def analytics(self):
        total_books = len(self.books)
        borrowed_books = len([b for b in self.books if not b.available])
        active_members = len(self.members)

        return f"""
----- Library Report -----
Total Books: {total_books}
Borrowed Books: {borrowed_books}
Active Members: {active_members}
--------------------------
"""


# --------------------------------------------------------------
# TASK 6 (BONUS): INTERACTIVE MENU
# ---------------------------------------------------------------

library = Library()

def menu():
    print("""
1. Add Book
2. Register Member
3. Borrow Book
4. Return Book
5. View Library Report
6. Exit
""")

while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        title = input("Book Title: ")
        author = input("Author: ")
        isbn = input("ISBN: ")
        library.add_book(Book(title, author, isbn))
        print("Book added successfully.\n")

    elif choice == "2":
        name = input("Member Name: ")
        member_id = input("Member ID: ")
        library.register_member(Member(name, member_id))
        print("Member registered.\n")

    elif choice == "3":
        mem = input("Member ID: ")
        isbn = input("ISBN: ")
        if library.lend_book(mem, isbn):
            print("Book borrowed successfully.\n")
        else:
            print("Borrowing failed.\n")

    elif choice == "4":
        mem = input("Member ID: ")
        isbn = input("ISBN: ")
        if library.take_return(mem, isbn):
            print("Book returned successfully.\n")
        else:
            print("Return failed.\n")

    elif choice == "5":
        print(library.analytics())

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.\n")
---------- Welcome to the Library Inventory System -----------


1. Add Book
2. Register Member
3. Borrow Book
4. Return Book
5. View Library Report
6. Exit

Book added successfully.


1. Add Book
2. Register Member
3. Borrow Book
4. Return Book
5. View Library Report
6. Exit

Goodbye!
 