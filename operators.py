a = 15
b = 4
ch = input("Enter a character: ")

print("Arithmetic Operators")
print(f"a = {a}, b = {b}")
print("Addition       :", a + b)
print("Subtraction    :", a - b)
print("Multiplication :", a * b)
print("Modulus        :", a % b)

print("\nRelational Operators")
print("a == b :", a == b)
print("a != b :", a != b)
print("a > b  :", a > b)
print("a < b  :", a < b)

print("\nLogical Operators")
print("(a > b) and (a != b) :", (a > b) and (a != b))
print("(a < b) or (a == b)  :", (a < b) or (a == b))
print("not (a > b)          :", not (a > b))

if ch.isupper():
    print(f"'{ch}' is an Uppercase Alphabet.")
elif ch.islower():
    print(f"'{ch}' is a Lowercase Alphabet.")
elif ch.isdigit():
    print(f"'{ch}' is a Digit.")
else:
    print(f"'{ch}' is a Special Character.")
