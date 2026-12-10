#day 5 Lists, tuples, dictionaries, sets
# Lists, deeper
fruits = ["apple", "banana", "mango"]
fruits[0]          #→ "apple"      (counting starts at 0, not 1)
fruits[-1]        # → "mango"      (-1 = last item)
fruits.append("orange")           #(adds to the end)
fruits.remove("banana")          # (removes an item)

#Tuples 
point = (10, 20)        # round brackets, not square
point[0]                 #→ 10     you can read it...

#Dictionaries 
person = {"name": "Jyothi", "age": 30, "city": "Toronto"}
person["name"]       # → "Jyothi" (look up by KEY, not by position)
person["age"] = 31                #(change a value)
person["job"] = "Data Analyst"    #(add a new pair)

#Sets 
nums = {1, 2, 2, 3, 3, 3}
print(nums)      #  → {1, 2, 3} (duplicates removed automatically)

# python
sentence = "data is fun and data is useful"
words = sentence.split()

counts = {}
for word in words:
    if word in counts:
        counts[word] = counts[word] + 1
    else:
        counts[word] = 1

print(counts)

#unique
unique = set([1, 1, 2, 3, 3])     # print it → {1, 2, 3}
days = ("Mon", "Tue", "Wed")      # print days[1] → Tue

#my test
marks = {"Asha": 80, "Ravi": 65, "Meena": 90}
print(marks["Ravi"])
marks["Asha"] = 85
marks["Kiran"] = 70
print(marks)

cities = ["Toronto", "Ottawa", "Toronto", "Halifax", "Ottawa"]
unique = set(cities)
print(unique)
print(len(unique))

days = ["Mon", "Tue", "Wed"]
days.append("Thu")
point = (5, 10)
print(days)

Fruits= ["apple", "banana", "Apple", "mango", "banana", "apple"]
counts = {}
for fruit in fruits:
    if fruit in counts:
        counts[fruit] = counts[fruit] + 1
    else:
        counts[fruit] = 1
print(counts)
