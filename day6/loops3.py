# The else block will NOT be executed if the loop is stopped by a break statement.

i = 1

while 1 < 6:
    i +=1
    if i ==2:
        continue
    if i ==4:
        break
    print(i)
else:
    print("Loop completed without break")