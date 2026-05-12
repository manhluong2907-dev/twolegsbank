class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

class Library:
    def __init__ (self):
        self.books =[]
    
    def add_book (self, title, author):
        book = Book(title, author)
        self.books.append(book)

    def show_books(self):
        for book in self.books:
            print(book.title, book.author, book.available)
    
    def borrow_book(self,title):
        for book in self.books:
            if book.title == title:
                if book.available:
                    book.available = False
                    print("book borrowed")
                else:
                    print("Book is not available")
                return
        print("Book not found")
        
    
    def return_book(self, title):
        for book in self.books:
            if book.title == title:
                book.available = True
                print("book returned")
            else:
                print("book was not borrowed")
        return
    
    def search_book(self, title):
        for book in self.books:
            if book.title == title:
                print(book.title, book.author)
            return
        print("Book not found")
        
    
    def remove_book(self,title):
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                print("book removed")
            return
        print("Book not found")
        

lib = Library()

while True:

    print("\n1 Add book")
    print("2 Show books")
    print("3 Borrow book")
    print("4 Return book")
    print("5 Search book")
    print("6 Remove book")
    print("7 Exit")

    choice = int(input("Choose: "))

    if choice == 1:

        title = input("Title: ")
        author = input("Author: ")

        lib.add_book(title,author)
    elif choice == 2:
        lib.show_books()

    elif choice == 3:

        title = input("Book to borrow: ")
        lib.borrow_book(title)

    elif choice == 4:

        title = input("Book to return: ")

        lib.return_book(title)

    elif choice == 5:

        title = input("Search title: ")

        lib.search_book(title)

    elif choice == 6:

        title = input("Remove title: ")
        lib.remove_book(title)

    elif choice == 7:

        print("Exit program")
        break

    else:

        print("Invalid choice")