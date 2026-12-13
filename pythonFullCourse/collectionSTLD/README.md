# Python Collections (`collectionSTLD`)

This folder contains definitions and hands-on examples for Python's four core collection types (**Set**, **Tuple**, **List**, and **Dictionary**), plus `frozenset`.

---

## Definitions & Comparison

| Collection | Syntax | Ordered | Changeable (Mutable) | Allows Duplicates |
| :--- | :--- | :--- | :--- | :--- |
| **List** | `["a", "b"]` | Yes | Yes | Yes |
| **Tuple** | `("a", "b")` | Yes | No (Immutable) | Yes |
| **Set** | `{"a", "b"}` | No | Add/Remove only (elements immutable) | No |
| **Dictionary** | `{"k": "v"}` | Yes (Python 3.7+) | Yes | No duplicate keys |

- **List**: A collection that is ordered, changeable, and allows duplicate members.
- **Tuple**: A collection that is ordered, unchangeable (immutable), and allows duplicate members.
- **Set**: A collection that is unordered, unindexed, and does not allow duplicate members (you can add/remove items, while `frozenset` is completely immutable).
- **Dictionary**: A collection of `key: value` pairs that is ordered, changeable, and does not allow duplicate keys.

---

## Files in This Folder (One by One)

### 1. [PythonCollection.txt](./PythonCollection.txt)
Quick reference notes defining List, Tuple, Set, and Dictionary.

---

### 2. [List.py](./List.py)
Demonstrates creating, accessing, modifying, looping, sorting, copying, and joining lists (including commented-out practice sections).

**Key concepts & examples:**
- **List comprehension** (active):
  ```python
  fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
  newlist = [x for x in fruits if "n" in x]
  print(newlist)  # ['banana', 'mango']
  ```
- **Sorting & reversing** (active):
  ```python
  thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
  thislist.sort()              # Ascending
  thislist.sort(reverse=True)  # Descending
  thislist.reverse()           # Reverse current order
  ```
- **Copying & joining** (active):
  ```python
  mylist = thislist.copy()
  list1 = ["a", "b", "c"]
  list2 = [1, 2, 3]
  list2.extend(list1)          # Modifies list2 in place
  list3 = list1 + list2        # Creates a new combined list
  ```
- **Additional methods in commented-out examples**:
  - Looping with `for x in thislist`, `range(len(thislist))`, `while`, and comprehension `[print(x) for x in thislist]`.
  - Adding/removing: `append()`, `insert()`, `extend()`, `remove()`, `pop()`, `del`, and `clear()`.
  - Indexing & slicing: `thislist[1]`, `thislist[-1]`, `thislist[2:5]`, `thislist[:4]`, `thislist[2:]`.
  - Membership & constructor: `"apple" in thislist`, `list(("apple", "banana", "cherry"))`.

---

### 3. [Tuple.py](./Tuple.py)
Demonstrates tuple unpacking, joining, looping, and tuple workarounds for modification.

**Key concepts & examples:**
- **Tuple unpacking** (active):
  ```python
  fruit = ("apple", "banana", "cherry")
  (green, yellow, red) = fruit
  print(green)  # apple
  ```
- **Using `*` (asterisk) to capture remaining items as a list** (active):
  ```python
  fruits = ("apple", "mango", "papaya", "pineapple", "cherry")
  (green, *tropic, red) = fruits
  print(tropic)  # ['mango', 'papaya', 'pineapple']
  ```
- **Joining & looping** (active):
  ```python
  tuple3 = tuple1 + tuple2
  for fruit in fruits:
      print(fruit)
  ```
- **Additional concepts in commented-out examples**:
  - Updating a tuple by converting to a `list`, modifying it, and converting back to `tuple`.
  - Single-item tuple trailing comma: `("apple ",)` is a `tuple`, whereas `("apple")` is a `str`.
  - Indexing, slicing, `in` check, and `tuple(...)` constructor.

---

### 4. [Set.py](./Set.py)
Demonstrates `frozenset` and standard `set` operations.

**Key concepts & examples:**
- **`frozenset` (immutable set)** (active):
  ```python
  x = frozenset({"apple", "banana", "cherry"})
  print(x)
  print(type(x))  # <class 'frozenset'>
  ```
- **Additional concepts in commented-out examples**:
  - Creating sets with `{...}` or `set(...)`, checking `len()`, and membership with `in`.
  - Adding/removing: `add()`, `update()`, `remove()`, `discard()`, `clear()`, `del`.
  - Set operations: `union()` / `|` operator, and `difference()`.

---

### 5. [dict.py](./dict.py)
Demonstrates nested dictionaries and dictionary CRUD/iteration operations.

**Key concepts & examples:**
- **Nested dictionaries & nested iteration** (active):
  ```python
  child1 = {"name": "Emil", "year": "2004"}
  child2 = {"name": "Emil", "year": "2004"}
  child3 = {"name": "Emil", "year": "2004"}

  myfamily = {
      "child1": child1,
      "child2": child2,
      "child3": child3,
  }

  for x, obj in myfamily.items():
      print(x)
      for y in obj:
          print(y + "", obj[y])
  ```
- **Additional concepts in commented-out examples**:
  - Accessing & checking: `thisdict["model"]`, `get("model")`, `keys()`, `values()`, `items()`, `"model" in thisdict`.
  - Updating & adding: `thisdict["year"] = 2018`, `update({...})`.
  - Removing: `pop()`, `popitem()`, `del`, `clear()`.
  - Copying & constructor: `copy()`, `dict(thisdict)`, `dict(name="john", age=36, country="Norway")`.

---

## How to Run

From this directory:
```bash
python3 List.py
python3 Tuple.py
python3 Set.py
python3 dict.py
```
