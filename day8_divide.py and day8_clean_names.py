#division that never crashes 
def divide(a, b):
    try:
        return float(a) / float(b)
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except ValueError:
        return "Please enter numbers only"
print(divide(10, 2))      # 5.0
print(divide(10, 0))      # Cannot divide by zero
print(divide("ten", 2))   # Please enter numbers only

#clean messy names
names = [" jyothi ", "RAVI", "", " meena", "  ", "KIRAN"]

cleaned = []
for name in names:
    cleaned_name = name.strip().title()
    if cleaned_name != "":
        cleaned.append(cleaned_name)

print(cleaned)
