from app.models import User,Book
from app import app, db
from werkzeug.security import generate_password_hash, check_password_hash
fsort = {
    'hobby':lambda book:book.interest,
    'time':lambda book: book.year,
    'score':lambda book: book.score,
    'kong':lambda book: len(book.name),
}
c:str = 'kong'
with app.app_context():
    def kmp(search1):
        if search1 == '' or search1 == None:
            return Book.query.all()
        bookfind = []
        books = Book.query.all()
        for book in books:
            if search1 in book.name:
                bookfind.append(book)
            if book.name in search1:
                bookfind.append(book)
        return sorted(bookfind,key=fsort[c],reverse=True)
    search1 = '公'
    print(kmp(search1))
    print(kmp(None))
    '''
        book = Book.query.filter_by(name='公共').first()
        book.is_borrowed = True
        db.session.commit()
        book = Book.query.filter_by(name='公共').first()
        print(book.is_borrowed)
    '''
    '''
    user = User.query.filter_by(username='wuhaowei').first()
    print(user.password)
    print(user.check_password('1887415157'))
    #user.set_password('1887415157')
    #db.session.commit()
    '''