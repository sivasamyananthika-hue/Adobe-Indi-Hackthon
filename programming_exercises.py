
# ADOBE INDIA HACKATHON - WEEK 1

# 1. Variables and Data Types
name = "Student"
age = 20
percentage = 85.5
is_student = True

print("1. VARIABLES AND DATA TYPES")
print(name, type(name))
print(age, type(age))
print(percentage, type(percentage))
print(is_student, type(is_student))

# 2. Input and Output
print("\n2. INPUT AND OUTPUT")
a = 15
b = 25
print("Sum:", a + b)

# 3. Even or Odd
print("\n3. EVEN OR ODD")
number = 12

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# 4. Largest of Three Numbers
print("\n4. LARGEST OF THREE")
x, y, z = 10, 30, 20

if x > y and x > z:
    print(x)
elif y > z:
    print(y)
else:
    print(z)

# 5. Positive, Negative or Zero
print("\n5. NUMBER CHECK")
n = -5

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")

# 6. For Loop
print("\n6. FOR LOOP")
for i in range(1, 6):
    print(i)

# 7. While Loop
print("\n7. WHILE LOOP")
i = 1
while i <= 5:
    print(i)
    i += 1

# 8. Sum of Numbers
print("\n8. SUM OF NUMBERS")
total = 0
for i in range(1, 11):
    total += i

print("Sum:", total)

print("\nAdobe Week 1 Practice Completed")
