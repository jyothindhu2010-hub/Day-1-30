# Defining and calling 
def greet(name):
    print("Hello", name)

greet("Jyothi")     
greet("Ravi")      

# temp converter 
def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

print(to_fahrenheit(0))      → 32.0
print(to_fahrenheit(100))    → 212.0
print(to_fahrenheit(37))     → 98.6

#prime checker 
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

print(is_prime(7))     → True
print(is_prime(8))     → False
print(is_prime(13))    → True
