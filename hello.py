# Break & Continue - Print all Odd Numbers, when reached on 7 break the loop.

for i in range(1,11):
    if i % 2 == 0:
        continue
    if i == 7:
        break
    print (i)