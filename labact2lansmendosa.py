class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        if not book:
            raise ValueError("Book name cannot be empty.")
        self.books.append(book)
        print(f"'{book}' has been added to the library.")

    def borrow_book(self, book):
        if book not in self.books:
            raise ValueError("Book not available in the library.")
        self.books.remove(book)
        print(f"You have borrowed '{book}'.")

    def return_book(self, book):
        if not book:
            raise ValueError("Book name cannot be empty.")
        self.books.append(book)
        print(f"You have returned '{book}'.")

def safe_input(prompt):
    try:
        return input(prompt)
    except EOFError:
        return None

try:
    library_name = safe_input("Enter library name: ")
    if library_name is None or library_name.strip() == "":
        library_name = "Default Library"
        print("\nNo input provided, using default library name: 'Default Library'")

    library = Library(library_name)

    while True:
        print("\n1. Add Book")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. View Books")
        print("5. Exit")

        choice = safe_input("Choose an option: ")

        if choice == "1":
            book = safe_input("Enter book name: ")
            if book:
                library.add_book(book)
            else:
                print("Book name cannot be empty.")

        elif choice == "2":
            book = safe_input("Enter book name to borrow: ")
            if book:
                library.borrow_book(book)
            else:
                print("Book name cannot be empty.")

        elif choice == "3":
            book = safe_input("Enter book name to return: ")
            if book:
                library.return_book(book)
            else:
                print("Book name cannot be empty.")

        elif choice == "4":
            print("Available books:", library.books)

        elif choice == "5":
            print("Thank you for using the library system.")
            break

        else:
            print("Invalid choice. Please try again.")

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Something went wrong:", e)