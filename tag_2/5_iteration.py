"""
Iteration: for und while
"""
values = [12.2, 43.32, 43.9, 3]

# for loop iteriert über die Liste
for value in values:
    # wenn value KEIN String ist, quadriere value
    if not isinstance(value, str):
        print(value**2)

print("*" * 40)
# Zahlen von 1 - 10 ausgeben via range
for number in range(1, 11):
    print(number)

# Gegeben sind zwei Listen, die an den Indizes sachlich zusammenhängen
students = ["Bob", "Alice", "Grumpy"]
grades = [1, 2, 1]

# range von 0 bis 3-1 => [0, 1, 2] oldschool Variante
for i in range(len(students)):
    print(f"{students[i]}: {grades[i]}")

print("*" * 40)
students = ["Bob", "Alice", "Grumpy"]
grades = [1, 2, 1]
# zip (Reissverschluss) pythonische Variante
for student, grade in zip(students, grades):
    print(student, grade)