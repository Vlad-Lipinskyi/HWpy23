print("Завдання 1")

def sumRecursive(n):
    if n <= 1:
        return n
    return n + sumRecursive(n - 1)

print(sumRecursive(15))


print("")
print("Завдання 2")
input1 = input("Введіть рядок: ")
def reverseString(text):
    if len(text) <= 1:
        return text
    return reverseString(text[1:]) + text[0]

print(reverseString(input1))


print("")
print("Завдання 3")
input2 = input("Введіть рядок: ")
def countX(text2):
    if text2 == "":
        return 0
    
    if text2[0] == "x" or text2[0] == "х":
        first = 1
    else:
        first = 0

    return first + countX(text2[1:])

print(countX(input2))