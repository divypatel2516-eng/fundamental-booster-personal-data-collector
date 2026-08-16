# Fundamental Booster: Interactive Personal Data Collector

## Project Overview

The **Interactive Personal Data Collector** is a beginner-level Python project created to demonstrate fundamental Python programming concepts.

The program asks the user for basic personal information, stores the information in variables, performs calculations, demonstrates type conversion, and displays the data type and memory ID of selected variables.

## Objectives

This project demonstrates the following Python concepts:

* `print()` function
* `input()` function
* Variables
* Strings
* Integers
* Floating-point numbers
* Arithmetic operators
* Type casting
* Formatted strings
* `type()` function
* `id()` function
* Basic input processing
* Simple calculations

## Information Collected

The program asks the user to enter:

1. Name
2. Age
3. Height in metres
4. Favourite number

The entered values are converted into appropriate Python data types.

| Information      | Python Data Type |
| ---------------- | ---------------- |
| Name             | `str`            |
| Age              | `int`            |
| Height           | `float`          |
| Favourite number | `int`            |

## Data Processing

After collecting the information, the program performs several calculations.

### Estimated Birth Year

The program estimates the user's birth year using:

```text
birth year = current year - age
```

For example, if the age is 20 and the current year is 2026:

```text
2026 - 20 = 2006
```

This is an estimate because the exact birth year depends on whether the user's birthday has occurred during the current year.

### Height Conversion

The program initially stores height as a `float`.

For example:

```text
1.75
```

The program also converts the height to an integer using:

```python
int(height)
```

This removes the decimal portion. Therefore:

```text
1.75 → 1
```

This conversion is demonstrated only to explain type casting; it should not be interpreted as a rounded measurement.

## Python Functions Demonstrated

### `print()`

The `print()` function is used to display instructions, results, calculations, and messages to the user.

### `input()`

The `input()` function collects information entered by the user.

By default, `input()` returns a string, so numerical input must be converted using type casting.

### `int()`

`int()` converts a value into an integer.

Example:

```python
age = int(input("Enter your age: "))
```

### `float()`

`float()` converts a value into a floating-point number.

Example:

```python
height = float(input("Enter your height in meters: "))
```

### `type()`

The `type()` function displays the data type of a variable.

Example:

```python
type(age)
```

### `id()`

The `id()` function returns the identity of an object during the program's execution.

Example:

```python
id(age)
```

The value returned by `id()` is implementation-dependent and should not be treated as a permanent memory address.

## Operators Used

The project demonstrates basic arithmetic operators:

* `+` addition
* `-` subtraction
* `*` multiplication
* `/` division

Examples include calculating the estimated birth year, next year's age, height in centimetres, and half of the user's height.

## Assumptions

The following assumptions were made:

1. The current year used by the project is 2026.
2. Birth year is estimated by subtracting the entered age from 2026.
3. The user enters their age as a whole number.
4. Height is entered in metres and may contain decimal values.
5. The favourite number is entered as a whole number.
6. The user provides valid input in the requested format.
7. Converting height from `float` to `int` removes the decimal portion rather than mathematically rounding the value.
8. The `id()` value is displayed for educational purposes and may differ each time the program runs.

## How to Run

Make sure Python 3 is installed on your computer.

Open a terminal in the project folder and run:

```bash
python main.py
```

On some systems, you may need to use:

```bash
python3 main.py
```

Follow the prompts displayed by the program.

## Example

A sample interaction could look like:

```text
Enter your name: Rahul
Enter your age: 20
Enter your height in meters: 1.75
Enter your favourite number: 7

Name: Rahul
Age: 20 years
Estimated birth year: 2006
Favourite number: 7

Height: 1.75 metres
Height in centimetres: 175.0 cm
```

The actual `type()` and `id()` output will depend on the Python environment and the values entered.



## Learning Outcomes

After completing this project, the learner should understand how to:

* Receive input from a user.
* Store information in variables.
* Work with strings, integers, and floats.
* Convert input into appropriate data types.
* Perform basic arithmetic operations.
* Use formatted strings to display information.
* Inspect a variable's type using `type()`.
* Inspect an object's identity using `id()`.
* Organize a small Python project.

## Originality

This project is intended as an original implementation of the requirements for the Fundamental Booster assignment. The code should be reviewed, understood, and modified by the student where appropriate before submission.

## License

This project is intended for educational use.
