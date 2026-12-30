#LibraryMangeSystem.py
class Book:
    def __init__(self, idx, title, author):
        self.id = idx
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed =True
            return True
        else:
            return False

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            return True
        else:
            return False

    def status(self):
        return "可借阅" if not self.is_borrowed else "已借阅"

class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        self.books[book.id] = book

    def borrow_book(self, book_id):
        if book_id in self.books and self.books[book_id].borrow():
            print("图书{}借阅成功".format(self.books[book_id].title))
        else:
            print("图书{}无法借阅".format(self.books[book_id].title))

    def return_book(self, book_id):
        if book_id in self.books and self.books[book_id].return_book():
            print("图书{}归还成功".format(self.books[book_id].title))
        else:
            print("图书归还出错")

    def list_books(self):
        print(self.books.items())
        for book in self.books.values():
            print("ID:{:<4}, 书名:{:20}, 作者:{:15}, 状态:{:10}"\
                  .format(book.id, book.title, book.author, book.status()))

def main(i):
    if i == '1':
        id = input('')
        title = input('')
        author = input('')
        book = Book(id, title, author)
        lib.add_book(book)
    
    if i == '2':
        id = input('')
        lib.borrow_book(id)

    if i == '3':
        id = input('')
        lib.return_book(id)

    if i == '4':
        lib.list_books()

    if i == '5':
        for x in range(1,7):
            book = Book(str(x), f'lms{x}', 'lwb'*x)
            lib.add_book(book)
        

lib = Library()
while True:
    i  = input('''\n1.add_book
2.borrow_book
3.return_book
4.list_book\n''')
    main(i)
