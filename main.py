n = int(input("Enter a number: "))
b = bin(n)[2:]
r = b[::-1]
print("Binary:", b)
print("Reversed binary:", r)
print("Reversed number:", int(r, 2))
