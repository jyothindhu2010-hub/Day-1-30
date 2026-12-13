# Step 1 - create the sales file
with open("sales.csv", "w") as file:
    file.write("product,amount\n")
    file.write("apple,100\n")
    file.write("banana,50\n")
    file.write("apple,150\n")
    file.write("mango,80\n")
    file.write("banana,70\n")

# Step 2 - read it back and total per product
totals = {}
with open("sales.csv", "r") as file:
    lines = file.readlines()

for line in lines[1:]:          # [1:] skips the header row
    line = line.strip()         # remove the hidden \n at the end
    product, amount = line.split(",")
    amount = float(amount)      # text -> number
    if product in totals:
        totals[product] = totals[product] + amount
    else:
        totals[product] = amount

print(totals)

