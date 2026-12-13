# Python Learning Repository

A personal Python learning workspace containing exercises, scripts, object-oriented programming examples, module/package demos, datasets, and Jupyter notebooks.

---

## Repository Structure

```text
python learning/
├── README.md
├── pythonFullCourse/          # Full-course scripts, exercises, file handling & collections
│   ├── README.md
│   └── collectionSTLD/        # Deep dive into Set, Tuple, List, and Dictionary
│       └── README.md
├── basics/                    # Core Python fundamentals, functions, recursion & mini-exercises
│   └── classlearing/          # Class & OOP practice scripts
├── oop/                       # Object-Oriented Programming (constructors, methods, inheritance)
├── calculator/                # Python modules & __name__ == "__main__" demo
├── csv/                       # CSV/Excel datasets & Pandas notebook
└── jupyter/                   # Machine Learning Jupyter notebook
```

---

## Sections Overview

### 1. [pythonFullCourse/](./pythonFullCourse/README.md)
Structured Python full-course scripts covering:
- **Basics & Type Casting**: [hello.py](./pythonFullCourse/hello.py), [Typecasting.py](./pythonFullCourse/Typecasting.py), [userInput.py](./pythonFullCourse/userInput.py)
- **Loops & Control Flow**: [ForLoop.py](./pythonFullCourse/ForLoop.py), [nested_Loop.py](./pythonFullCourse/nested_Loop.py), [timelineCounter.py](./pythonFullCourse/timelineCounter.py)
- **Collections**: [collection.py](./pythonFullCourse/collection.py), [dictionary.py](./pythonFullCourse/dictionary.py), [2Dlist.py](./pythonFullCourse/2Dlist.py), and the [collectionSTLD/](./pythonFullCourse/collectionSTLD/README.md) folder (`List.py`, `Tuple.py`, `Set.py`, `dict.py`, `PythonCollection.txt`)
- **Mini Projects & Exercises**: [Exercise1Area.py](./pythonFullCourse/Exercise1Area.py), [Exercise2ShoppingCart.py](./pythonFullCourse/Exercise2ShoppingCart.py), [ExcShoppingcart.py](./pythonFullCourse/ExcShoppingcart.py), [madlibsgame.py](./pythonFullCourse/madlibsgame.py), [Quizgame.py](./pythonFullCourse/Quizgame.py)
- **File Handling & Date/Time**: [FileHandling.py](./pythonFullCourse/FileHandling.py), [FileCreating.py](./pythonFullCourse/FileCreating.py), [file.py](./pythonFullCourse/file.py), [DateTimePy.py](./pythonFullCourse/DateTimePy.py)

---

### 2. `basics/` & `basics/classlearing/`
Core Python practice scripts covering:
- **I/O, Data Types & Conditionals**: `hello.py`, `inputoutput.py`, `mutipleinput.py`, `datatype.py`, `typecasting.py`, `if_Demo.py`, `array_demo.py`
- **Functions, Scope & Functional Programming**: `func_arg.py`, `global_demo.py`, `inner.py`, `higher_demo.py`, `deco.py`, `lambda_demo.py`, `filter_map_reduce.py`
- **Recursion**: `recursion.py`, `fact_demo.py`, `fact_recusion.py`
- **OOP & Practice**: `classlearning.py`, `inheretence.py`, `useself.py`, `rockpaper.py`, `Demo.py`, `amazing.py`, `pytho.py`, `telu.py`, `item.csv`
- **`basics/classlearing/`**: `LoginSytem.py`, `sell.py`, `session5.py`, `set.py`, `shop.py`

---

### 3. `oop/`
Focused Object-Oriented Programming examples:
- [cons.py](./oop/cons.py) — `__new__` constructor vs `__init__` initializer.
- [demo.py](./oop/demo.py) — Class variables vs instance variables, instance methods, `@classmethod`, and `@staticmethod`.
- [inheritance.py](./oop/inheritance.py) — Single-level, multi-level, and multiple inheritance with Method Resolution Order (MRO).

---

### 4. `calculator/`
Demonstrates creating and importing Python modules:
- [calc.py](./calculator/calc.py) — Defines `add()` and `sub()` with an `if __name__ == "__main__":` guard.
- [demo.py](./calculator/demo.py) — Imports and calls functions from `calc`.

---

### 5. `csv/` & `jupyter/`
Data analysis and machine learning practice:
- [csv/PandasLoadingframe.ipynb](./csv/PandasLoadingframe.ipynb) — Loading and working with DataFrames using Pandas.
- Sample datasets in `csv/`: `Life Expectancy Data.csv`, `Life Expectancy Data2.csv`, `Marks.xlsx`, `Titanic-Dataset.csv`, `nyc_airlines.csv`, `nyc_airports.csv`, `nyc_flights.csv`, `nyc_planes.csv`, `nyc_weather.csv`, `students1.csv`.
- [jupyter/MachineLearning.ipynb](./jupyter/MachineLearning.ipynb) — Machine learning experiments in Jupyter Notebook.

---

## Getting Started

1. **Run any Python script**:
   ```bash
   python3 path/to/script.py
   ```
2. **Open Jupyter Notebooks**:
   ```bash
   jupyter notebook
   ```
   (or open `.ipynb` files directly in VS Code / your IDE).
