#Print numbers 1–100 but skip multiples of 3
for i in range (1,101):
    if i%3==0:
        continue
    print(i)
