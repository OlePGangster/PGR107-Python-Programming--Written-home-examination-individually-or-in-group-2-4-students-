from Book import Book
from Library import Library

# --- Creating an object of the library class --- #
library = Library()

# --- Pre-created books --- #
library.add_book(Book("1984", "George Orwell", 328))
library.add_book(Book("The Hobbit", "J.R.R. Tolkien", 310))
library.add_book(Book("Clean Code", "Robert C. Martin", 464))
library.add_book(Book("The Pragmatic Programmer", "Andy Hunt", 352))

# --- Using while True to loop back to the main menu after the user has selected a choice --- #
while True:
    print("\nWelcome to the library! What do you want to do?")
    print("1: Add a new Book")
    print("2: Remove a book")
    print("3: Return a book")
    print("4: Borrow a book")
    print("5: List all books")
    print("6: Quit")

    choice = input("> ")

    # --- Using if else statement for compatibility reasons --- #

    # --- Allow the user to put in books themselves --- #
    if choice == "1":
        title = input("Enter the title of the book: ")
        author = input("Enter the author of the book: ")
        pages = input("Enter the number of pages: ")

        if not pages.isdigit():
            print("Pages must be a number.")
            continue

        # --- Creates a new Book object based on the user's input and stores it in the books array --- #
        new_book = Book(title, author, int(pages))
        library.add_book(new_book)
        print("Book added.")

    elif choice == "2":
        title = input("Enter the title of the book to remove: ")
        library.remove_book(title)

    elif choice == "3":
        title = input("Enter the title of the book to return: ")
        library.check_in(title)

    elif choice == "4":
        title = input("Enter the title of the book to borrow: ")
        library.check_out(title)

    elif choice == "5":
        print("\nBooks in the library:")
        library.list_books()

    elif choice == "6":
        print("Goodbye!")
        break

    # --- If the user types in letters or special characters this message will display ---#
    else:
        print("Invalid choice, try again.")
