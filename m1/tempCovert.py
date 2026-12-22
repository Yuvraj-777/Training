def intoCelcius(fah):
    cel = (fah - 32) * 5 / 9
    return cel

def intoFahrenheit(cel):
    fah = (cel * 9 / 5) + 32
    return fah

fah = input("Enter temperature in Fahrenheit: ")
cel = intoCelcius(float(fah))
print(f"Temperature in Celsius is: {cel}")

fah = intoFahrenheit(float(cel))
print(f"Temperature in Fahrenheit is: {fah}")