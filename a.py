class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            return f"You have borrowed '{self.title}' by {self.author}."
        else:
            return f"Sorry, '{self.title}' is already borrowed."
    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            return f"You have returned '{self.title}' by {self.author}."
        else:
            return f"'{self.title}' was not borrowed."


book1 = Book("1000,ABC")
book2 = Book("2000,XYZ")
Book3 = Book("3000,LMN")



