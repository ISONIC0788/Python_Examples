# Python Full Course (`pythonFullCourse`)

A collection of beginner-to-intermediate Python scripts covering core syntax, loops, collections (List, Tuple, Set, Dictionary, 2D collections), file handling, date/time, and interactive mini-projects.

---

## Table of Contents

1. [Python Collections Overview & Definitions](#python-collections-overview--definitions)
2. [Basics, Variables & Type Casting](#basics-variables--type-casting)
3. [Loops & Control Flow](#loops--control-flow)
4. [Python Collections (Top-Level Scripts)](#python-collections-top-level-scripts)
5. [Python Collections Deep Dive (`collectionSTLD/`)](#python-collections-deep-dive-collectionstld)
6. [Mini Projects & Exercises](#mini-projects--exercises)
7. [File Handling & Date/Time](#file-handling--datetime)
8. [How to Run](#how-to-run)

---

## Python Collections Overview & Definitions

Python provides four built-in collection data types for storing multiple values in a single variable:

| Collection | Syntax | Ordered | Changeable (Mutable) | Allows Duplicates | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **List** | `["a", "b"]` | Yes | Yes | Yes | General-purpose sequence |
| **Tuple** | `("a", "b")` | Yes | No (Immutable) | Yes | Faster than lists; good for fixed data |
| **Set** | `{"a", "b"}` | No | Add/Remove only | No | Unindexed; `frozenset` is fully immutable |
| **Dictionary** | `{"k": "v"}` | Yes (3.7+) | Yes | No duplicate keys | Stores `key: value` pairs |

- **2D Collection**: A collection made up of other collections (e.g., a list of lists or a tuple of tuples), useful for grids, tables, and keypads.

---

## Basics, Variables & Type Casting

### 1. [hello.py](./hello.py)
Introduces Python's four basic data types and f-string formatting.
- **Topics**: `str`, `int`, `float`, `bool`, and `f"..."` strings.
- **Example**:
  ```python
  first_name = "Bro"
  age = 25
  price = 10.99
  is_student = False
  print(f"Hello {first_name}")
  print(f"You are {age} years old")
  ```

### 2. [Typecasting.py](./Typecasting.py)
Demonstrates converting variables between types using `int()`, `float()`, `str()`, and `bool()`, and checking types with `type()`.
- **Example**:
  ```python
  gpa = 3.2
  gpa = int(gpa)       # 3
  age = float(25)      # 25.0
  age = str(age)       # "25.0"
  age += "1"           # "25.01"
  name = bool("Bro Code")  # True
  ```

### 3. [userInput.py](./userInput.py)
Shows how to read user input with `input()` (which always returns a `str`) and cast it to `int` for arithmetic.
- **Example**:
  ```python
  name = input("What is your name?:")
  age = int(input("How old are your?: "))
  age = age + 1
  print(f"Hello {name}!")
  print(f"You are {age} years old")
  ```

---

## Loops & Control Flow

### 4. [ForLoop.py](./ForLoop.py)
Demonstrates `for` loops over `range()`, strings, `reversed()`, step values, `continue`, and `break`.
- **Example** (active code):
  ```python
  for x in range(1, 21):
      if x == 13:
          # continue  # skips 13
          break       # terminates the loop at 13
      else:
          print(x)
  ```

### 5. [nested_Loop.py](./nested_Loop.py)
Demonstrates a loop inside another loop (outer loop for rows, inner loop for columns) to print a custom symbol rectangle.
- **Example**:
  ```python
  rows = int(input("Enter the # of rows"))
  columns = int(input("Enter the # of columns"))
  symbol = input("Enter a symbol to use: ")

  for x in range(rows):
      for y in range(columns):
          print(symbol, end="")
      print("")
  ```

### 6. [timelineCounter.py](./timelineCounter.py)
A countdown timer using `time.sleep(1)` and a reverse `range()` loop, formatting output as `HH:MM:SS`.
- **Example**:
  ```python
  import time
  my_time = int(input("Enter the time in seconds:"))
  for x in range(my_time, 0, -1):
      seconds = x % 60
      minutes = int(x / 60) % 60
      hours = int(x / 3600)
      print(f"{hours:02}:{minutes:02}:{seconds:02}")
      time.sleep(1)
  print("TIME'S UP!")
  ```

---

## Python Collections (Top-Level Scripts)

### 7. [collection.py](./collection.py)
Summarizes List, Set, and Tuple definitions and common methods (`append`, `remove`, `insert`, `sort`, `reverse`, `clear`, `index`, `count`, slicing, `add`, `pop`).
- **Active example (Tuple)**:
  ```python
  fruits = ("apple", "orange", "banana", "coconut", "coconut")
  print("pineapple" in fruits)        # False
  print(fruits.index("apple"))        # 0
  print(fruits.count("coconut"))      # 2
  for fruit in fruits:
      print(fruit)
  ```

### 8. [dictionary.py](./dictionary.py)
Demonstrates dictionary `{key: value}` pairs with country capitals and methods like `get()`, `update()`, `pop()`, `popitem()`, `clear()`, `keys()`, `values()`, and `items()`.
- **Example**:
  ```python
  capitals = {
      "USA": "Washington D.C.",
      "India": "New Delhi",
      "China": "Beijing",
      "Russia": "Moscow",
  }
  for key, value in capitals.items():
      print(f"{key}:{value}")
  ```

### 9. [2Dlist.py](./2Dlist.py)
Demonstrates 2D collections using a 2D list of groceries (commented) and a 2D tuple representing a phone keypad (active).
- **Example**:
  ```python
  num_pad = ((1, 2, 3),
             (4, 5, 6),
             (7, 8, 9),
             ("*", 0, "#"))

  for numbers in num_pad:
      for num in numbers:
          print(num, end=" ")
      print()
  ```

---

## Python Collections Deep Dive (`collectionSTLD/`)

See [collectionSTLD/README.md](./collectionSTLD/README.md) for full details and examples of every file in that folder:
- [collectionSTLD/PythonCollection.txt](./collectionSTLD/PythonCollection.txt) — Quick definitions of List, Tuple, Set, and Dictionary.
- [collectionSTLD/List.py](./collectionSTLD/List.py) — List comprehensions, sorting, reversing, copying, extending, joining, indexing, and modifying.
- [collectionSTLD/Tuple.py](./collectionSTLD/Tuple.py) — Tuple unpacking, `*` wildcard unpacking, joining, looping, and immutability workarounds.
- [collectionSTLD/Set.py](./collectionSTLD/Set.py) — `frozenset`, set creation, adding/removing, `union()`, `|`, and `difference()`.
- [collectionSTLD/dict.py](./collectionSTLD/dict.py) — Nested dictionaries, iteration with `.items()`, updating, copying, and removing keys.

---

## Mini Projects & Exercises

### 10. [Exercise1Area.py](./Exercise1Area.py)
Calculates the area of a rectangle from user-provided `length` and `width` (`float`).
```python
length = float(input("Enter the length:"))
width = float(input("Enter the width:"))
area = length * width
print(f"The Area is: {area} cm")
```

### 11. [Exercise2ShoppingCart.py](./Exercise2ShoppingCart.py)
Single-item shopping cart calculator: asks for item name, price (`float`), and quantity (`int`), then prints the total cost.

### 12. [ExcShoppingcart.py](./ExcShoppingcart.py)
Interactive multi-item shopping cart using two lists (`foods` and `prices`) inside a `while True` loop until the user enters `q`, then displays all items and the total price.

### 13. [madlibsgame.py](./madlibsgame.py)
Word fill-in-the-blank story generator using `input()` for adjectives, a noun, and an `-ing` verb, printed with f-strings.

### 14. [Quizgame.py](./Quizgame.py)
A 5-question multiple-choice quiz game using tuples (`questions`, `options`, `answers`) and a list (`guesses`), tracking score and printing a summary with percentage.

---

## File Handling & Date/Time

### 15. [FileHandling.py](./FileHandling.py)
Reads [demotext.txt](./demotext.txt) using both `with open(...) as f:` (automatic closing) and manual `open()` / `read()` / `readline()` / `close()`.

### 16. [FileCreating.py](./FileCreating.py)
Demonstrates file modes:
- `"a"` (append) to add content to `demotext.txt`
- `"w"` (write/overwrite) to replace content in `demotext.txt`
- `"x"` (exclusive create, commented) and `os.remove("demo.txt")` to delete a file.

> **Note**: `FileCreating.py` calls `os.remove("demo.txt")` at the end; if `demo.txt` does not exist, Python raises `FileNotFoundError`.

### 17. [file.py](./file.py)
Safely checks whether `demofile.txt` exists with `os.path.exists()` before calling `os.remove()`.

### 18. [demotext.txt](./demotext.txt)
Sample text file used by `FileHandling.py` and `FileCreating.py`.

### 19. [DateTimePy.py](./DateTimePy.py)
Uses Python's `datetime` module to print the current timestamp, year, and weekday name (`%A`).
```python
import datetime
x = datetime.datetime.now()
print(x)
print(x.year)
print(x.strftime("%A"))
```

---

## How to Run

Make sure you have Python 3 installed, then run any script from the `pythonFullCourse` directory:

```bash
cd "pythonFullCourse"
python3 Quizgame.py
```
