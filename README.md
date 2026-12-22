# Library Management System

A small Python 3.12+ project demonstrating abstract classes, inheritance,
encapsulation, polymorphism, class attributes and exception handling.

## Run the project

```bash
python3 main.py
```

On Windows, use:

```bash
python main.py
```

## Reflection

### 1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

`LibraryItem` is abstract because it defines common behaviour while requiring each
specific item type to provide its own late-fee calculation. If `DVD` does not
implement `late_fee()`, Python treats `DVD` as abstract too and prevents us from
creating a `DVD` object, raising a `TypeError`.

### 2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

Accessing `item.__available` from outside the class raises an `AttributeError`
because the double-underscore attribute is name-mangled. We use `is_available()`
to check availability through a controlled public method without exposing the
private attribute directly.

### 3. What is the difference between LibraryItem.total_items and self.title?

`LibraryItem.total_items` is a class attribute shared by all library item
instances, and it tracks the total number of items created. `self.title` is an
instance attribute, so each object has its own title.
