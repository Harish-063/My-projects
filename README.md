# 🐍 Python `print()` Function Examples (Advanced Basics)

This repository contains Python code demonstrating fundamental, yet powerful, uses of the built-in `print()` function, which is essential for displaying output and debugging.

The primary file, `Python print() Function.py`, covers modern Python techniques for output formatting and control.

## 📁 File: `Python print() Function.py`

### 1. Using f-strings for Dynamic Formatting

This section shows how to use **f-strings** (Formatted String Literals, Python 3.6+) for concise and highly readable variable substitution and expression embedding within strings.

* **Variables Used:** `name = "Harish"`, `program_number = 1`
* **Example Code Snippet:**
    ```python
    print(f"👋 Hello, my name is {name}.")
    print(f"The result of 5 * 10 is {5 * 10}.")
    ```

### 2. Controlling Output with the `end` Argument

This section demonstrates how to override the default behavior of the `print()` function, which normally adds a newline character (`\n`) at the end of every call.

* **Single-line Output:** Shows how to use `end=" "` to keep sequential print statements on the same line.
    ```python
    print("This will be followed by a space...", end=" ")
    print("...and this appears on the same line.")
    ```
* **Custom Separator Loop:** Demonstrates using `end=","` within a loop to print a sequence of numbers separated by commas, all on a single line.
    ```python
    # Code snippet for loop output: 1, 2, 3,
    print("Counting up:", end="")
    for i in range(1, 4):
        print(f" {i}", end=",")
    print("\n") 
    ```

---


## 💡 Expected Console Output

``` Running the script will produce output similar to the following:
👋 Hello, my name is Harish.
This is my **1st** simple program.
The result of 5 * 10 is 50.
------------------------------
This will be followed by a space... ...and this appears on the same line.
Counting up: 1, 2, 3,

------------------------------
```

## 🤝 Contribution

Feel free to fork this repository or suggest improvements to these basic examples!
