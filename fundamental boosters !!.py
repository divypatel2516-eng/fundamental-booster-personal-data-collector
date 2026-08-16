'''Python  (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.'''
# Fundamental Booster
# Interactive Personal Data Collector
# Author: divy patel

print("=" * 55)
print("       WELCOME TO THE PERSONAL DATA COLLECTOR")
print("=" * 55)

print("\nThis program will collect some basic information from you.")
print("It will then process your information and demonstrate")
print("Python variables, data types, operators, type casting,")
print("type(), and id().\n")

# ---------------------------------------------------------
# Collect information from the user
# ---------------------------------------------------------

name = input("Enter your name: ")

age = int(input("Enter your age: "))

height = float(input("Enter your height in meters: "))

favourite_number = int(input("Enter your favourite number: "))

print("\nThank you! Your information has been collected.")

# ---------------------------------------------------------
# Data processing
# ---------------------------------------------------------

# Assumption:
# The program uses the current year (2026) to estimate
# the user's birth year by subtracting their age.
current_year = 2026

birth_year = current_year - age

# Arithmetic operations
next_year_age = age + 1
age_five_years_ago = age - 5
height_in_centimetres = height * 100
half_height = height / 2

# Type conversion demonstration
height_as_integer = int(height)
... 
... # ---------------------------------------------------------
... # Display processed information
... # ---------------------------------------------------------
... 
'''... print("\n" + "=" * 55)
... print("             PROCESSED INFORMATION")
... print("=" * 55)'''
... 
'''... print(f"Name: {name}")
... print(f"Age: {age} years")
... print(f"Estimated birth year: {birth_year}")
... print(f"Favourite number: {favourite_number}")'''
... 
'''... print(f"\nHeight: {height} metres")
... print(f"Height in centimetres: {height_in_centimetres} cm")
... print(f"Half of your height: {half_height} metres")'''
... 
'''... print(f"\nNext year, you will be {next_year_age} years old.")
... print(f"Five years ago, you were approximately {age_five_years_ago} years old.")'''
... 
... # ---------------------------------------------------------
... # Type casting demonstration
... # ---------------------------------------------------------
... 
'''... print("\n" + "=" * 55)
... print("             TYPE CONVERSION")
... print("=" * 55)'''
... 
'''... print(f"Original height: {height}")
... print(f"Original height data type: {type(height)}")'''
... 
'''... print(f"\nHeight converted from float to integer: {height_as_integer}")
... print(f"Converted height data type: {type(height_as_integer)}")'''
... 
'''... print("\nExplanation:")
... print("The height was originally stored as a float because")
... print("it can contain decimal values.")
... print("Using int() converts the float into an integer by")
... print("removing the decimal portion.")'''

# ---------------------------------------------------------
# Display type() and id() information
# ---------------------------------------------------------

print("\n" + "=" * 55)
print("          VARIABLE TYPE AND MEMORY INFORMATION")
print("=" * 55)

print("\nVariable: name")
print(f"Value: {name}")
print(f"Data type: {type(name)}")
print(f"Memory ID: {id(name)}")

print("\nVariable: age")
print(f"Value: {age}")
print(f"Data type: {type(age)}")
print(f"Memory ID: {id(age)}")

print("\nVariable: height")
print(f"Value: {height}")
print(f"Data type: {type(height)}")
print(f"Memory ID: {id(height)}")

print("\nVariable: favourite_number")
print(f"Value: {favourite_number}")
print(f"Data type: {type(favourite_number)}")
print(f"Memory ID: {id(favourite_number)}")

print("\nVariable: birth_year")
print(f"Value: {birth_year}")
print(f"Data type: {type(birth_year)}")
print(f"Memory ID: {id(birth_year)}")

# ---------------------------------------------------------
# Final summary
# ---------------------------------------------------------

print("\n" + "=" * 55)
print("                  FINAL SUMMARY")
print("=" * 55)

print(f"""
Name              : {name}
Age               : {age}
Estimated Birth   : {birth_year}
Height            : {height} metres
Height            : {height_in_centimetres} centimetres
Favourite Number  : {favourite_number}
""")

print("=" * 55)
print("Thank you for using the Personal Data Collector!")
print("Keep practicing and explore more of Python.")
