# NumPy Foundations Practice

This repository contains basic practical exercises utilizing the NumPy library in Python.

## 📌 Covered Exercises
* Loading the library and checking its version
* Array creation using `np.arange()` and `np.full()`
* Basic array filtering and element replacement
* Conditional indexing with bitwise operators (`&`, `|`)
* Array slicing and calculating sums

## 💻 Sample Code from the Project

```python
# Extracting positive even integers and reversing the result
arr = np.array([-10, -2, 0, 3, 4, 8, 15, -5, 12, 20])
positive_even = arr[(arr>0) & (arr%2 == 0)]
print(positive_even[::-1]) # Output: [20 12  8  4]
