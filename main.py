# main.py
from models import Book, DVD, LibraryItem, Magazine, Member


def main():
    # Create one item of each required type.
    book = Book("Python 101", 1, "A. Rao")
    magazine = Magazine("Science Today", 2, 42)
    dvd = DVD("Planet Earth", 3, 90)

    # An extra item lets us demonstrate the borrowing limit.
    extra_book = Book("Clean Code", 4, "Robert C. Martin")

    alice = Member("Alice", 101)
    bob = Member("Bob", 102, max_items=1)

    print("LIBRARY MANAGEMENT SYSTEM")
    print("-------------------------")

    # 1. Borrowing and the already-borrowed error.
    try:
        alice.borrow(book)
        print("Alice borrowed:", book.describe())
        bob.borrow(book)
    except ValueError as e:
        print("Could not borrow:", e)

    # 2. Borrow up to Alice's limit, then try to borrow one more.
    try:
        alice.borrow(magazine)
        print("Alice borrowed:", magazine.describe())
        alice.borrow(dvd)
        print("Alice borrowed:", dvd.describe())
        alice.borrow(extra_book)
    except ValueError as e:
        print("Could not borrow:", e)

    print("Alice's borrowed items:", alice.borrowed_titles())

    # 3. Returning an item that this member did not borrow.
    try:
        bob.return_item(book)
    except ValueError as e:
        print("Could not return:", e)

    # 4. Returning an item and calculating its late fee.
    try:
        fee = alice.return_item(book, days_late=3)
        print(f'Alice returned "{book.title}". Late fee: Rs {fee}')
    except ValueError as e:
        print("Could not return:", e)

    # 5. The same member cannot borrow the same item twice.
    try:
        alice.borrow(magazine)
        alice.borrow(magazine)
    except ValueError as e:
        print("Could not borrow:", e)

    # 6. Polymorphism: the same method works for every item type.
    print("\nLate fees for 3 days:")
    items = [book, magazine, dvd]
    for item in items:
        print(
            item.describe(),
            "-> late fee for 3 days: Rs",
            item.late_fee(3)
        )

    # 7. Encapsulation: private availability is not directly accessible.
    print("\nEncapsulation check:")
    try:
        print(book.__available)
    except AttributeError:
        print("Cannot access book.__available directly (AttributeError).")
    print("Book availability through is_available():", book.is_available())

    # 8. Class attribute shared by every item object.
    print("\nTotal items created:", LibraryItem.total_items)


if __name__ == "__main__":
    main()
