#inputs for welcome message and input and float conversion
print("Hello! My name is Rion, and this is my temperature converter!")

fltTempInput = input("Enter a temperature: ")

try:
    fltTempValue = float(fltTempInput)
except ValueError:
    print("Invalid temperature input. Please enter a number.")
    exit()

# ask for fahrenheit or celsius
strTempType = input("Is the temp F for Fahrenheit or C for Celsius? ")

# Convert temperature based on input
if strTempType in ['F', 'f']:
    
    if fltTempValue > 212:
        print("Temp can not be > 212")
    else:
        fltCelsius = (5.0 / 9.0) * (fltTempValue - 32)
        print("The Celsius equivalent is:", round(fltCelsius, 1))

elif strTempType in ['C', 'c']:
    
    if fltTempValue > 100:
        print("Temp can not be > 100")
    else:
        fltFahrenheit = ((9.0 / 5.0) * fltTempValue) + 32
        print("The Fahrenheit equivalent is:", round(fltFahrenheit, 1))

else:
    print("Enter a F or C")
