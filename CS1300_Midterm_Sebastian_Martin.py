F = C * 9 / 5 + 32
C = (F - 32) * 5 / 9
Celsius = float (input (f"Enter the temperature in Celsius: "))
unit = input("Convert to Celsius or Fahrenheit? Enter C or F: ").strip().upper()

if unit == "C":
    F = float(input("Enter the temperature in Fahrenheit: "))
    C = (F - 32) * 5 / 9
    print(f"{F:g}°F is {C:g}°C")
elif unit == "F":
    C = float(input("Enter the temperature in Celsius: "))
    F = C * 9 / 5 + 32
    print(f"{F:g}°C is {F:g}°F")
else:
    print("Invalid choice. Enter C or F.")
    