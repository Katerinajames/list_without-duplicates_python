numbers = []
n = 10
i = 0

while i < n:
    new = int(input("Enter a number\n"))
    if new not in numbers:
        numbers.append(new)
        i += 1

print("--------------------")
print("Our list without duplicates")
for index in range(len(numbers)):
    print("%d %d" % (index, numbers[index]))
print("--------------------")
