# NumPy Assignment Solutions

This repository contains Python solutions for all 40 NumPy questions and the 10 additional student-data exercises from the supplied assignment PDF.

## Requirements

- Python 3.8 or later
- NumPy

Install NumPy:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python numpy_assignment_solutions.py
```

## Important note about the final 10 exercises

The supplied PDF lists the student-data questions but does not include the student matrix or its values. To make the program runnable, the script uses a clearly labelled **sample dataset** with columns:

1. Age
2. Math marks
3. Science marks

Replace the `students = np.array([...])` sample values in the script with the actual matrix supplied by your teacher, if available. Do not submit the sample values as your original class data.

## Topics covered

- Creating NumPy arrays
- Indexing and slicing
- Array shape and dimensions
- Arithmetic and matrix multiplication
- Reshaping, flattening, concatenation and splitting
- Sorting, filtering and conditional replacement
- Statistical operations
- Random integer generation
- Working with student marks data

## GitHub upload

Create a new GitHub repository, for example `numpy-assignment-solutions`, then upload:

- `numpy_assignment_solutions.py`
- `README.md`
- `requirements.txt`
