# def convert_temperature(value, unit):
#     if unit == 'C':
#         return (value * 9/5) + 32, 'F'
#     elif unit == 'F':
#         return (value - 32) * 5/9, 'C'
#     else:
#         return None, None

# # Get user input
# value = float(input("Enter the temperature value: "))
# unit = input("Enter the unit (C/F): ").upper()

# converted, new_unit = convert_temperature(value, unit)

# if new_unit:
#     print(f"{value}°{unit} = {converted:.2f}°{new_unit}")
# else:
#     print("Invalid unit entered.")

def convert_temperature(value,unit):
    if unit == 'c':
        return (value *9/5) + 32,'F'
    elif unit == 'f':
        return (value -32) *9/5,'C'
    else:
        return None,None
    
value = float(input("Enter the temperature value:"))
unit = input("Enter the unit (C/F): ").upper()
convered,new_unit = convert_temperature(value,unit)

if new_unit:
    print(f" {value}")