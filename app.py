# ===============================
# Python Data Types – Full Demo
# ===============================

print("🔹 TEXT TYPE")
name = "Rana Fathima"
print(name, type(name))


print("\n🔹 NUMERIC TYPES")
age = 21              # int
price = 99.99         # float
z = 2 + 3j            # complex

print(age, type(age))
print(price, type(price))
print(z, type(z))


print("\n🔹 SEQUENCE TYPES")

# list (mutable)
marks = [80, 85, 90]
marks.append(95)
print(marks, type(marks))

# tuple (immutable)
colors = ("red", "green", "blue")
print(colors, type(colors))

# range
numbers = range(1, 6)
print(list(numbers), type(numbers))


print("\n🔹 MAPPING TYPE")

student = {
    "name": "Rana",
    "age": 21,
    "course": "Python"
}
print(student, type(student))


print("\n🔹 SET TYPES")

# set (unique values)
nums = {1, 2, 3, 3, 4}
print(nums, type(nums))

# frozenset (immutable set)
fs = frozenset([10, 20, 30])
print(fs, type(fs))


print("\n🔹 BOOLEAN TYPE")

is_logged_in = True
is_admin = False
print(is_logged_in, type(is_logged_in))
print(is_admin, type(is_admin))


print("\n🔹 BINARY TYPES")

# bytes
b = b"hello"
print(b, type(b))

# bytearray
ba = bytearray(b"hello")
ba[0] = 72   # h → H
print(ba, type(ba))

# memoryview
mv = memoryview(b)
print(mv, type(mv))


print("\n🔹 NONE TYPE")

result = None
print(result, type(result))


print("\n✅ Program executed successfully!")
