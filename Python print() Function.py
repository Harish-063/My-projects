## 1. Using f-strings for dynamic and readable output formatting
# f-strings provide a concise and readable way to embed expressions inside string literals.

name = "Harish"       #Here name and program_number are variables.
program_number = 1    #Harish and 1 are the data stored in the variables.

print(f"👋 Hello, my name is {name}.")
print(f"This is my **{program_number}st** simple program.")
print(f"The result of 5 * 10 is {5 * 10}.") # Can embed expressions

print("-" * 30) # Separator line

## 2. Demonstrating the 'end' argument
# The 'end' argument specifies what to print after the last object.
# The default is a newline character ('\n').

print("This will be followed by a space...", end=" ")
print("...and this appears on the same line.")

print("Counting up:", end="")
for i in range(1, 4):
    print(f" {i}", end=",")   #Here end="," is used to print "," instead of moving to a new line.
print("\n") # Print a final newline

print("-" * 30)

