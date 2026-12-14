# Count even and odd numbers from this array numbers = [10, 15, 20, 25, 30, 35]

numbers = [10, 15, 20, 25, 30, 35]
ec= 0
oc= 0
for i in (numbers):
    if (i % 2==0):
        ec +=1
    else:
        oc +=1
print(ec)
print(oc)