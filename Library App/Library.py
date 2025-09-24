# --- Library class basically stores all functions --- #

# --- Most functions use title as a parameter to access the user input from the main menu in main.py --- #
class Library:
    def __init__(self):
        self.books = []

    # --- Adds all books to a books array created in the constructor --- #
    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower(): # --- Using .lower() to prevent case sensitivity --- #
                self.books.remove(book)
                print(f"Removed: {book.title}")
                return
        print("Book not found.")

    def check_out(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                # --- Checking to see if the boolean is false. If it is, change it to true to tell the program
                #     That a user has rented a book --- #
                if not book.is_checked_out:
                    book.is_checked_out = True
                    print(f"{book.title} has been borrowed.")
                else:
                    print("Book already checked out.")
                return
        print("Book not found.")

    def check_in(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                # --- Similar to renting out a book, if the user returns a book by it's title (Using .lower()
                #     to prevent case sensitivity, revert the is_checked_out bool to False, to signify the user
                #     has returned the book --- #
                if book.is_checked_out:
                    book.is_checked_out = False
                    print(f"{book.title} has been returned.")
                else:
                    print("Book wasn't checked out.")
                return
        print("Book not found.")

    def list_books(self):
        if not self.books:
            print("Library is empty.")
        else:
            # --- Loops through all books and prints their string representations --- #
            for book in self.books:
                print(book)