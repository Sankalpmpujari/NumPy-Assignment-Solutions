"""
NUMPY ASSIGNMENT – SOLUTIONS
Questions 1–40 and 10 additional student-data exercises.

Requirements:
    pip install numpy

Run:
    python numpy_assignment_solutions.py

Note:
    The PDF does not provide the student dataset for the final 10 exercises.
    A clearly labelled sample dataset is included below so the exercises run.
    Replace that sample data with your teacher's actual matrix if one is supplied.
"""

import numpy as np


def main():
    print("=" * 70)
    print("NUMPY ASSIGNMENT – QUESTIONS 1 TO 40")
    print("=" * 70)

    # 1. Create a NumPy array from a list.
    q1 = np.array([1, 2, 3, 4, 5])
    print("\n1.", q1)

    # 2. Access the element at index 2.
    q2 = np.array([10, 20, 30, 40])[2]
    print("\n2.", q2)

    # 3. Integers from 1 to 10.
    q3 = np.arange(1, 11)
    print("\n3.", q3)

    # 4. Five zeros.
    q4 = np.zeros(5, dtype=int)
    print("\n4.", q4)

    # 5. A 3 x 3 array of ones.
    q5 = np.ones((3, 3), dtype=int)
    print("\n5.\n", q5)

    # 6. Shape of a 2 x 3 array.
    q6 = np.array([[1, 2, 3], [4, 5, 6]])
    print("\n6.", q6.shape)

    # 7. Number of dimensions.
    q7 = np.array([[1, 2], [3, 4], [5, 6]])
    print("\n7.", q7.ndim)

    # 8. Slice from index 1 through index 3 (index 3 is included).
    arr8 = np.array([10, 20, 30, 40, 50])
    print("\n8.", arr8[1:4])

    # 9. Multiply every element by 10.
    arr9 = np.array([1, 2, 3, 4, 5])
    print("\n9.", arr9 * 10)

    # 10. Sum, mean, maximum and minimum.
    arr10 = np.array([12, 5, 8, 20, 15])
    print("\n10. Sum:", np.sum(arr10))
    print("    Mean:", np.mean(arr10))
    print("    Maximum:", np.max(arr10))
    print("    Minimum:", np.min(arr10))

    # 11. Extract even numbers.
    arr11 = np.arange(1, 11)
    print("\n11.", arr11[arr11 % 2 == 0])

    # 12. Sort in ascending order.
    arr12 = np.array([5, 2, 8, 1, 9, 3])
    print("\n12.", np.sort(arr12))

    # 13. Indices of values greater than 50.
    arr13 = np.array([10, 60, 30, 80, 45, 90])
    print("\n13.", np.where(arr13 > 50)[0])

    # 14. Reshape into 2 x 3.
    arr14 = np.array([1, 2, 3, 4, 5, 6])
    print("\n14.\n", arr14.reshape(2, 3))

    # 15. Element-wise arithmetic.
    a15 = np.array([1, 2, 3])
    b15 = np.array([4, 5, 6])
    print("\n15. Addition:", a15 + b15)
    print("    Subtraction:", a15 - b15)
    print("    Multiplication:", a15 * b15)
    print("    Division:", a15 / b15)

    # 16. Matrix multiplication.
    a16 = np.array([[1, 2], [3, 4]])
    b16 = np.array([[5, 6], [7, 8]])
    print("\n16.\n", np.matmul(a16, b16))

    # 17. Transpose.
    arr17 = np.array([[1, 2, 3], [4, 5, 6]])
    print("\n17.\n", arr17.T)

    # 18. Replace values greater than 3 with 100.
    arr18 = np.array([1, 2, 3, 4, 5])
    arr18[arr18 > 3] = 100
    print("\n18.", arr18)

    # 19. Create 5 x 5 array and extract second row and third column.
    arr19 = np.arange(1, 26).reshape(5, 5)
    print("\n19. Matrix:\n", arr19)
    print("    Second row:", arr19[1, :])
    print("    Third column:", arr19[:, 2])

    # 20. Row sums, column sums, overall mean and values > 45.
    arr20 = np.array([[10, 20, 30],
                      [40, 50, 60],
                      [70, 80, 90]])
    print("\n20. Row sums:", np.sum(arr20, axis=1))
    print("    Column sums:", np.sum(arr20, axis=0))
    print("    Overall mean:", np.mean(arr20))
    print("    Elements greater than 45:", arr20[arr20 > 45])

    # 21. Even numbers from 2 to 20.
    print("\n21.", np.arange(2, 21, 2))

    # 22. Ten equally spaced values from 0 to 1 (inclusive).
    print("\n22.", np.linspace(0, 1, 10))

    # 23. Index of maximum value.
    arr23 = np.array([3, 7, 2, 9, 4, 8])
    print("\n23.", np.argmax(arr23))

    # 24. Reverse an array.
    arr24 = np.array([10, 20, 30, 40, 50])
    print("\n24.", arr24[::-1])

    # 25. Unique values.
    arr25 = np.array([1, 2, 2, 3, 4, 4, 5])
    print("\n25.", np.unique(arr25))

    # 26. Count values greater than 25.
    arr26 = np.array([10, 30, 15, 40, 25, 50])
    print("\n26.", np.count_nonzero(arr26 > 25))

    # 27. Convert 1D array into 3 x 3.
    arr27 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
    print("\n27.\n", arr27.reshape(3, 3))

    # 28. Flatten a 2D array into 1D.
    arr28 = np.array([[1, 2], [3, 4], [5, 6]])
    print("\n28.", arr28.flatten())

    # 29. Concatenate two arrays.
    a29 = np.array([1, 2, 3])
    b29 = np.array([4, 5, 6])
    print("\n29.", np.concatenate((a29, b29)))

    # 30. Split into three equal parts.
    arr30 = np.array([1, 2, 3, 4, 5, 6])
    print("\n30.", np.split(arr30, 3))

    # 31. Population standard deviation (NumPy default ddof=0).
    arr31 = np.array([10, 20, 30, 40, 50])
    print("\n31.", np.std(arr31))

    # 32. Population variance (NumPy default ddof=0).
    arr32 = np.array([2, 4, 6, 8, 10])
    print("\n32.", np.var(arr32))

    # 33. Cumulative sum.
    arr33 = np.array([1, 2, 3, 4, 5])
    print("\n33.", np.cumsum(arr33))

    # 34. Cumulative product.
    arr34 = np.array([1, 2, 3, 4, 5])
    print("\n34.", np.cumprod(arr34))

    # 35. Replace odd values with -1.
    arr35 = np.array([1, 2, 3, 4, 5, 6, 7])
    arr35[arr35 % 2 != 0] = -1
    print("\n35.", arr35)

    # 36. Maximum value in each row.
    arr36 = np.array([[1, 5, 3],
                      [8, 2, 6],
                      [4, 9, 7]])
    print("\n36.", np.max(arr36, axis=1))

    # 37. Minimum value in each column.
    arr37 = np.array([[5, 2, 8],
                      [1, 7, 3],
                      [6, 4, 9]])
    print("\n37.", np.min(arr37, axis=0))

    # 38. 4 x 4 identity matrix.
    print("\n38.\n", np.eye(4, dtype=int))

    # 39. 3 x 3 random integers from 1 to 20, inclusive.
    # A fixed seed makes this example reproducible.
    rng = np.random.default_rng(seed=42)
    print("\n39.\n", rng.integers(1, 21, size=(3, 3)))

    # 40. Common elements in two arrays.
    a40 = np.array([1, 2, 3, 4, 5])
    b40 = np.array([3, 4, 5, 6, 7])
    print("\n40.", np.intersect1d(a40, b40))

    print("\n" + "=" * 70)
    print("ADDITIONAL EXERCISES – STUDENT DATA")
    print("=" * 70)

    # IMPORTANT:
    # The assignment PDF does not include the original student matrix.
    # The following is SAMPLE DATA ONLY. Replace it with the actual data
    # provided by your teacher, keeping the same column order.
    #
    # Columns: [Age, Math, Science]
    students = np.array([
        [18, 92, 85],
        [19, 78, 88],
        [18, 95, 72],
        [20, 85, 91],
        [17, 89, 78]
    ])

    print("\nSample student matrix (Age, Math, Science):\n", students)

    # Exercise 1. Get the shape of the matrix.
    print("\nExercise 1. Shape:", students.shape)

    # Exercise 2. Average age of students.
    print("Exercise 2. Average age:", np.mean(students[:, 0]))

    # Exercise 3. Math marks of all students.
    print("Exercise 3. Math marks:", students[:, 1])

    # Exercise 4. Highest Science mark.
    print("Exercise 4. Highest Science mark:", np.max(students[:, 2]))

    # Exercise 5. Details of students scoring more than 90 in Math.
    print("Exercise 5. Students with Math > 90:\n",
          students[students[:, 1] > 90])

    # Exercise 6. Increase Math marks by 5.
    updated_students = students.copy()
    updated_students[:, 1] += 5
    print("Exercise 6. Matrix after adding 5 to Math marks:\n",
          updated_students)

    # Exercise 7. Count students younger than 19.
    print("Exercise 7. Students younger than 19:",
          np.count_nonzero(students[:, 0] < 19))

    # Exercise 8. Average marks in each subject (Math and Science).
    print("Exercise 8. Average Math and Science marks:",
          np.mean(students[:, 1:3], axis=0))

    # Exercise 9. Students scoring at least 80 in both subjects.
    condition = (students[:, 1] >= 80) & (students[:, 2] >= 80)
    print("Exercise 9. Students with at least 80 in both subjects:\n",
          students[condition])

    # Exercise 10. Replace Science marks below 75 with 0.
    updated_science = students.copy()
    updated_science[updated_science[:, 2] < 75, 2] = 0
    print("Exercise 10. Matrix after replacing Science marks below 75:\n",
          updated_science)


if __name__ == "__main__":
    main()
