roll = input("Enter roll number: ")
p = int(input("PF marks: "))
ic = int(input("IC marks: "))
cg = int(input("CG marks: "))

total = p + ic + cg
avg = total / 3

print("Total =", total)
print("Average =", avg)