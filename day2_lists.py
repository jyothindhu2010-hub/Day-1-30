# day 2 - program

#1 
names = ["AA", "BB", "CC", "DD", "JJ"]
salaries = [8000, 5000, 7000, 9000, 11000, 6000]

print("Highest salary:", max(salaries))
print("Average salary:", sum(salaries) / len(salaries))

high = [s for s in salaries if s >= 7000 and s<= 9000]
print(high)

#2

names = input("your name:")
totalsalaries = int(input("enter your salary:"))

print("monthly salary:", totalsalaries / 12)
print("Average salary:", totalsalaries / len(salaries))

high = [salary for salary in salaries if salary > 7000]
print(high)

low = [salary for salary in salaries if salary < 7000]
print(low)

# 3
names = ["AA", "BB", "CC", "DD", "JJ"]
starts_j = [name for name in names if name.startswith("J")]
print(names)

#4 this is take last input name
starts_j = [name for name in names if name.startswith("J")]
print(names)

#5
names = input("your name:")
ends_j = [n for n in names if n.endswith("J")]
print(names)
