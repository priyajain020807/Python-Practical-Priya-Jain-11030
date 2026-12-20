# Name: Priya Jain
# Roll Number: 11030
# Unit: 3
# Question Number: 3.3
# Program: OOP Library Management System


from datetime import date, timedelta


# Book Class
class Book:

    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)


# Member Class
class Member:

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
        self.fine_balance = 0


# Library Class
class Library:

    default_loan_days = 14

    def __init__(self):
        self.catalog = []
        self.members = []
        self.transactions = []

    @classmethod
    def update_loan_days(cls, days):
        if days <= 0:
            raise ValueError("Loan days must be positive.")

        cls.default_loan_days = days

    def add_book(self, book):
        if not Book.validate_isbn(book.isbn):
            print("Invalid ISBN!")
            return

        self.catalog.append(book)
        print("Book added successfully!")

    def add_member(self, member):
        self.members.append(member)
        print("Member added successfully!")

    def issue_book(self, isbn, member_id):

        book = next(
            (b for b in self.catalog if b.isbn == isbn),
            None
        )

        member = next(
            (m for m in self.members if m.member_id == member_id),
            None
        )

        if book is None:
            print("Book not found!")
            return

        if member is None:
            print("Member not found!")
            return

        if not book.available:
            print("Book is not available!")
            return

        if len(member.borrowed_books) >= 3:
            print("Borrowing limit reached!")
            return

        book.available = False

        due_date = date.today() + timedelta(
            days=Library.default_loan_days
        )

        member.borrowed_books.append((book, due_date))

        self.transactions.append(
            "Issued: " + book.title + " to " + member.name
        )

        print("Book issued successfully!")
        print("Due Date:", due_date)

    def return_book(self, isbn, member_id):

        member = next(
            (m for m in self.members if m.member_id == member_id),
            None
        )

        if member is None:
            print("Member not found!")
            return

        for item in member.borrowed_books:

            book, due_date = item

            if book.isbn == isbn:

                today = date.today()

                late_days = max(0, (today - due_date).days)

                fine = late_days * 5

                member.fine_balance += fine

                member.borrowed_books.remove(item)

                book.available = True

                self.transactions.append(
                    "Returned: " + book.title + " by " + member.name
                )

                print("Book returned successfully!")
                print("Late Fine: Rs.", fine)
                print("Total Fine Balance: Rs.", member.fine_balance)

                return

        print("This member has not borrowed this book.")

    def search_book(self, keyword):

        found = False

        for book in self.catalog:

            if (keyword.lower() in book.title.lower()
                    or keyword.lower() in book.author.lower()):

                print("\nTitle:", book.title)
                print("Author:", book.author)
                print("ISBN:", book.isbn)
                print("Available:", book.available)

                found = True

        if not found:
            print("No matching book found.")

    def display_books(self):

        print("\n===== BOOK CATALOG =====")

        for book in self.catalog:

            print(
                book.title,
                "|",
                book.author,
                "| Available:",
                book.available
            )

    def display_transactions(self):

        print("\n===== TRANSACTION HISTORY =====")

        for transaction in self.transactions:
            print(transaction)


# Main Program
library = Library()

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Add Member")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Display All Books")
    print("7. Update Loan Days")
    print("8. Transaction History")
    print("9. Exit")

    try:

        choice = int(input("Enter your choice: "))

        if choice == 1:

            isbn = input("Enter ISBN: ")
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")

            book = Book(isbn, title, author)
            library.add_book(book)

        elif choice == 2:

            member_id = input("Enter Member ID: ")
            name = input("Enter Member Name: ")

            member = Member(member_id, name)
            library.add_member(member)

        elif choice == 3:

            isbn = input("Enter Book ISBN: ")
            member_id = input("Enter Member ID: ")

            library.issue_book(isbn, member_id)

        elif choice == 4:

            isbn = input("Enter Book ISBN: ")
            member_id = input("Enter Member ID: ")

            library.return_book(isbn, member_id)

        elif choice == 5:

            keyword = input("Enter Title or Author: ")
            library.search_book(keyword)

        elif choice == 6:

            library.display_books()

        elif choice == 7:

            days = int(input("Enter New Loan Days: "))

            Library.update_loan_days(days)

            print("Loan Period Updated Successfully!")

        elif choice == 8:

            library.display_transactions()

        elif choice == 9:

            print("Thank you for using Library System!")
            break

        else:
            print("Invalid Choice!")

    except ValueError as e:
        print("Error:", e)