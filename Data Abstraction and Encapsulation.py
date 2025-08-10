"""Data Abstraction which shows the esstential details
and hides the unneccesary details or hides the background details


Data Encapsulation : rapping od code and data into single unit."""

class Library:
    def __init__(self,books):
        self.books = books

    def list_books(self):
        print("Available")
        for book in self.books:
            print(book)


    def borroe_book(self,borrow_book):
        if borrow_book in self.books:
            print("get ur book now")
            self.books.remove(borrow_book)
        else:
            print("book not available")
    def recevie_book(self,receive_book):
        print("you have returned the book")
        self.books.append(receive_book)
        
books = ['c','java','python']
o=Library(books)
msg="""
1.display book
2.borrow book
3.return book
"""

while True:
    print(msg)
    ch = int(input("enter ur choice : "))
    if ch==1:
        o.list_books()

    elif ch==2:
        book=input("enter the book borrow : ")
        o.receive_book(book)
    else:
        print("thanks")
        quit()
