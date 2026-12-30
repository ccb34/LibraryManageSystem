#lms
from lms import Library,Book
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