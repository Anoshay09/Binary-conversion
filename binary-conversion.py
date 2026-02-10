num = float(input("Enter a decimal number: "))

num = int(num)   # converts 12.9 → 12

binary = ""

if num == 0:
    binary = "0"
else:
    while num > 0:
        binary = str(num % 2) + binary
        num = num // 2

print("Binary number is:", binary)
