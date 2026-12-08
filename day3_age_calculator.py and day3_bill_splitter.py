# day 3 - variables and strings 

name = input("Enter your name: ")
food = input("Enter your favourite food: ")
print(f"Hello, my name is {name} and I love {food}")

# int calculator

birth_year = int(input("Enter your birth year: "))
current_year = 2026
age = current_year - birth_year
print(f"You are {age} years old")

#test program
birthyear = int(input("Enter your birth year: "))
currentyear = 2026
age = currentyear - birthyear
print(f"You are {age} years old")

birthyear = int(input("Enter your birth year: "))
currentyear = 2026
age = currentyear - 1989
print(f"You are {age} years old")

# float calcualtor

bill = float(input("Enter total bill amount: "))
people = int(input("How many people? "))
each = bill / people
print(f"Each person pays: {each}")

#test program

bill = float(input("Enter total bill amount: "))
people = int(input("How many people? "))
each = bill / 11
print(f"Each person pays: {each}")

bill = float(input("Enter total bill amount: "))
each = bill / 5
print(f"Each person pays: {each}")

#this is accpet the whole number but not decimal
names = input("your name:")
totalsalaries = int(input("enter your salary:"))

print("monthly salary:", totalsalaries / 12)
print("Average salary:", totalsalaries / len(salaries))

high = [salary for salary in salaries if salary > 7000]
print(high)


#diff between 2 types 

name = "Jyothi"
print("Hello name")

name = "Jyothi"
print(f"Hello {name}")


name = input("Enter your name: ")
food = input("Enter your favourite food: ")
print("Hello, my name is Jyothi and I love food")

name = input("Enter your name: ")
food = input("Enter your favourite food: ")
print(f"Hello, my name is {name} and I love {food}")
