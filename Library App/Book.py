class Book:

    # --- Creating Book Object --- #
    def __init__(self, title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages
        self.is_checked_out = False

    # --- String representation of books --- #
    # --- Using a ternary operator to set book status (checked out / available) --- #
    def __str__(self):
        status = "Checked out" if self.is_checked_out else "Available"
        return f"'{self.title}' by {self.author}, {self.num_pages} pages - {status}"