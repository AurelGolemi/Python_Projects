c = float(input("Enter a temperature value in celsius: "))
f = c * (9 / 5) + 32
print(str(round(f)))

f = float(input("Enter a temperature value in fahrenheit: "))
c = (f - 32) / (9 / 5)
print(str(round(c)))