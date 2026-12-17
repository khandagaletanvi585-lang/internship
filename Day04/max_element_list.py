def largest(numbers):
    big = numbers[0]
    for num in numbers:
        if num > big:
            big = num
    return big
numbers = []
n = int(input("Enter how many numbers: "))
for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)
print("List:", numbers)
print("Largest number:", largest(numbers))