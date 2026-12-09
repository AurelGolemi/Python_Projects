c = float(input("Enter a temperature value in celsius: "))
f = c * (9 / 5) + 32
k = c + 273.15
print(str(round(f)))
print(str(round(k)))

f = float(input("Enter a temperature value in fahrenheit: "))
c = (f - 32) / (9 / 5)
k = (f + 459.67) * (5 / 9)
print(str(round(c)))
print(str(round(k)))

k = float(input("Enter a temperature value in kelvin: "))
c = k - 273.15
f = k * (9 / 5) - 459.67
print(str(round(c)))
print(str(round(f)))