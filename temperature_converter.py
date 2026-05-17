# User input
temperature = float(input("Enter temperature value: "))
unit = input("Enter unit (C/F): ")

# Celsius to Fahrenheit
if unit == "C":
    fahrenheit = (temperature * 9/5) + 32
    print("Temperature in Fahrenheit:", fahrenheit)

# Fahrenheit to Celsius
elif unit == "F":
    celsius = (temperature - 32) * 5/9
    print("Temperature in Celsius:", celsius)

# Invalid input
else:
    print("Invalid unit entered")