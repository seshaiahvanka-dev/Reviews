age = int(input("Enter Age\n"))
l1 = [1,2,3,4,5]
l2 = [6,7,8,9,10]
l3 = [11,12,13,14,15]
l4 = [16,17,18,19,20]
if age in l1:
   print(l1)
elif age in l2:
    print(l2)
elif age in l3:
    print(l3)
elif age in l4:
    print(l4)
else:
    print("Age Not found")
