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
